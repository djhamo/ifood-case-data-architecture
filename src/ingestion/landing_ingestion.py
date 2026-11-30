"""Ingestão dos arquivos originais da NYC TLC no Object Storage."""

import hashlib
import logging
import tempfile
from datetime import date
from pathlib import Path

import requests
from botocore.exceptions import ClientError

from src.storage.object_keys import build_yellow_taxi_key

LOGGER = logging.getLogger(__name__)

BASE_URL = "https://d37ci6vzurychx.cloudfront.net/trip-data"


def ingest_month(ctx, month: str) -> dict:
    """Realiza a ingestão de uma competência mensal."""

    storage = ctx.require_storage()
    bucket = ctx.bucket

    year, number = map(int, month.split("-"))

    # Valida a competência.
    date(year, number, 1)

    filename = f"yellow_tripdata_{year}-{number:02d}.parquet"
    source_url = f"{BASE_URL}/{filename}"

    LOGGER.info("Iniciando ingestão: %s", month)

    with tempfile.TemporaryDirectory(prefix="ifood-ingestion-") as directory:
        path = Path(directory) / filename
        digest = hashlib.sha256()

        # Realiza o download em blocos para evitar
        # carregar todo o arquivo em memória.
        with requests.get(
            source_url,
            stream=True,
            timeout=(10, 120),
        ) as response:
            response.raise_for_status()

            with path.open("wb") as file:
                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        file.write(chunk)
                        digest.update(chunk)

        checksum = digest.hexdigest()
        file_size = path.stat().st_size

        # Valida a assinatura básica do formato Parquet.
        with path.open("rb") as file:
            header = file.read(4)
            file.seek(-4, 2)
            footer = file.read(4)

        if header != b"PAR1" or footer != b"PAR1":
            raise ValueError(f"Arquivo Parquet inválido: {filename}")

        key = build_yellow_taxi_key(
            year=year,
            month=number,
            checksum=checksum,
        )

        LOGGER.info(
            "Download concluído: %s | %.2f MB",
            filename,
            file_size / 1024**2,
        )

        # Verifica se esta versão já existe no bucket.
        try:
            metadata = storage.head_object(
                Bucket=bucket,
                Key=key,
            )

        except ClientError as error:
            error_code = error.response["Error"]["Code"]

            if error_code not in {
                "404",
                "NoSuchKey",
                "NotFound",
            }:
                raise

            exists = False

        else:
            exists = True

        if exists:
            if (
                metadata["ContentLength"] != file_size
                or metadata.get("Metadata", {}).get("sha256") != checksum
            ):
                raise ValueError(f"Objeto existente com metadados divergentes: {key}")

            LOGGER.info(
                "Versão já existente no bucket: %s",
                key,
            )

            status = "IGNORADO"

        else:
            storage.upload_file(
                Filename=str(path),
                Bucket=bucket,
                Key=key,
                ExtraArgs={
                    "ContentType": "application/octet-stream",
                    "Metadata": {
                        "sha256": checksum,
                        "source-month": month,
                    },
                },
            )

            status = "SUCESSO"

            LOGGER.info("Upload concluído: %s", key)

        # Confirma os metadados após a persistência.
        metadata = storage.head_object(
            Bucket=bucket,
            Key=key,
        )

        if metadata["ContentLength"] != file_size:
            raise ValueError(f"Tamanho divergente após upload: {key}")

        if metadata.get("Metadata", {}).get("sha256") != checksum:
            raise ValueError(f"Checksum registrado divergente: {key}")

        return {
            "source_month": month,
            "source_url": source_url,
            "source_file": filename,
            "bucket": bucket,
            "object_key": key,
            "source_uri": f"s3://{bucket}/{key}",
            "sha256": checksum,
            "file_size_bytes": file_size,
            "status": status,
        }
