"""Exporta evidências de monitoramento sem alterar as fontes."""

import argparse
import hashlib
from pathlib import Path

from src.core.bootstrap import bootstrap


def export_r2(destination: Path) -> None:
    """Recupera relatórios JSON de monitoramento."""
    ctx = bootstrap(enable_storage=True)
    storage = ctx.require_storage()
    root = destination.resolve()
    for page in storage.get_paginator("list_objects_v2").paginate(
        Bucket=ctx.bucket, Prefix="monitoring/"
    ):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            if not key.endswith(".json"):
                continue
            target = (root / key).resolve()
            if not target.is_relative_to(root):
                raise ValueError("Chave fora do diretório autorizado.")
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                raise FileExistsError(target)
            storage.download_file(ctx.bucket, key, str(target))
            checksum = hashlib.sha256(target.read_bytes()).hexdigest()
            print(f"{key}: {checksum}")


def export_databricks(spark, destination: Path, catalog: str = "ifood_case") -> None:
    """Exporta tabelas operacionais pequenas, com limite explícito."""
    if not catalog.isidentifier():
        raise ValueError("Catálogo inválido.")
    destination.mkdir(parents=True, exist_ok=True)
    for name in (
        "ingestion_manifest",
        "pipeline_runs",
        "gold_pipeline_runs",
        "data_quality_results",
    ):
        table = f"{catalog}.monitoring.{name}"
        if not spark.catalog.tableExists(table):
            raise RuntimeError(f"Tabela ausente: {table}")
        frame = spark.table(table).limit(10001).toPandas()
        if len(frame) > 10000:
            raise ValueError(f"Limite de exportação excedido: {table}")
        frame.to_csv(destination / f"{name}.csv", index=False, mode="x")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Exporta relatórios JSON do R2.")
    parser.add_argument("destination", type=Path)
    export_r2(parser.parse_args().destination)
