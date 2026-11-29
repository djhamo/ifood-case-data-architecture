import logging
import os
import platform
import sys
from pathlib import Path

import yaml
from dotenv import load_dotenv

LOGGER = logging.getLogger(__name__)
ROOT = Path(__file__).resolve().parents[2]


def detect_environment() -> str:
    explicit = os.getenv("SPARK_ENV", "auto").lower()
    if explicit not in {"auto", "local", "databricks"}:
        raise ValueError(f"Invalid SPARK_ENV: {explicit}")
    if explicit != "auto":
        return explicit
    return "databricks" if os.getenv("DATABRICKS_RUNTIME_VERSION") else "local"


def load_settings(config_path: Path | None = None) -> dict:
    path = config_path or ROOT / "config" / "spark.yaml"
    with Path(path).open(encoding="utf-8") as stream:
        settings = yaml.safe_load(stream)["local"]
    settings["master"] = os.getenv("SPARK_MASTER", settings["master"])
    settings["shuffle_partitions"] = int(
        os.getenv("SPARK_SHUFFLE_PARTITIONS", str(settings["shuffle_partitions"]))
    )
    settings["delta_resolution"] = os.getenv(
        "DELTA_RESOLUTION", settings["delta_resolution"]
    ).lower()
    if settings["shuffle_partitions"] < 1:
        raise ValueError("SPARK_SHUFFLE_PARTITIONS must be positive")
    if settings["delta_resolution"] not in {"auto", "maven", "local"}:
        raise ValueError("DELTA_RESOLUTION must be auto, maven or local")
    return settings


def configure_windows(settings: dict) -> Path:
    home = Path(os.getenv("HADOOP_HOME") or ROOT / settings["hadoop_home"]).resolve()
    bin_path = home / "bin"
    for name in ("winutils.exe", "hadoop.dll"):
        if not (bin_path / name).is_file():
            raise FileNotFoundError(bin_path / name)
    os.environ["HADOOP_HOME"] = str(home)
    os.environ["PATH"] = str(bin_path) + os.pathsep + os.environ.get("PATH", "")
    return bin_path


def resolve_jars(settings: dict) -> str:
    directory = Path(os.getenv("DELTA_JARS_DIR") or Path.home() / ".ivy2" / "jars")
    delta = settings["delta_version"]
    scala = settings["scala_binary_version"]
    antlr = settings["antlr_version"]
    paths = [
        directory / name
        for name in (
            f"io.delta_delta-spark_{scala}-{delta}.jar",
            f"io.delta_delta-storage-{delta}.jar",
            f"org.antlr_antlr4-runtime-{antlr}.jar",
        )
    ]
    for path in paths:
        if not path.is_file():
            raise FileNotFoundError(path)
    return ",".join(path.resolve().as_uri() for path in paths)


def get_spark_session(
    app_name: str = "iFood Lakehouse", *, config_path: Path | None = None, managed_session=None
):
    """Return a managed session or initialize a local Delta-enabled session.

    Call before creating any local SparkContext. The caller owns shutdown of
    local sessions; never stop a managed Databricks session here.
    """
    from pyspark.sql import SparkSession

    load_dotenv(ROOT / ".env", override=False)
    environment = detect_environment()
    if managed_session is not None:
        return managed_session
    if environment == "databricks":
        return SparkSession.getActiveSession() or SparkSession.builder.getOrCreate()

    from importlib.metadata import version

    from pyspark import SparkContext

    settings = load_settings(config_path)
    if version("delta-spark") != settings["delta_version"]:
        raise RuntimeError("Installed delta-spark differs from spark.yaml")
    active = SparkSession.getActiveSession()
    if active is not None:
        if (
            active.conf.get("spark.sql.catalog.spark_catalog", "")
            != "org.apache.spark.sql.delta.catalog.DeltaCatalog"
            or active.sparkContext.pythonExec != sys.executable
        ):
            raise RuntimeError("Existing Spark session is incompatible; restart process")
        return active
    # Private PySpark state is used only to guard against a pre-existing JVM.
    if SparkContext._gateway is not None:
        raise RuntimeError("Spark JVM already initialized; restart process/kernel")
    windows = platform.system() == "Windows"
    if windows:
        configure_windows(settings)
    os.environ["PYSPARK_PYTHON"] = sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
    builder = (
        SparkSession.builder.master(settings["master"])
        .appName(app_name)
        .config("spark.ui.enabled", "false")
        .config("spark.sql.shuffle.partitions", str(settings["shuffle_partitions"]))
        .config("spark.databricks.delta.snapshotPartitions", str(settings["shuffle_partitions"]))
        .config("spark.pyspark.python", sys.executable)
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config(
            "spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"
        )
    )
    resolution = settings["delta_resolution"]
    if resolution == "auto":
        resolution = "local" if windows else "maven"
    if resolution == "local":
        builder = builder.config("spark.jars", resolve_jars(settings))
    else:
        from delta import configure_spark_with_delta_pip

        builder = configure_spark_with_delta_pip(builder)
    LOGGER.info("Starting Spark: environment=%s resolution=%s", environment, resolution)
    spark = builder.getOrCreate()
    if windows and not spark._jvm.org.apache.hadoop.io.nativeio.NativeIO.isAvailable():
        spark.stop()
        raise RuntimeError("Hadoop NativeIO unavailable; check DLL and restart kernel")
    return spark
