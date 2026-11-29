"""Padronização das chaves do armazenamento de objetos."""

import re
from datetime import date
from pathlib import PurePosixPath


def build_yellow_taxi_key(
    year: int,
    month: int,
    checksum: str,
) -> str:
    """
    Gera a chave de armazenamento de um arquivo Yellow Taxi.

    A chave é independente do sistema operacional.
    """

    # Valida a competência solicitada.
    date(year, month, 1)

    # Valida o formato do checksum SHA-256.
    if not re.fullmatch(r"[a-fA-F0-9]{64}", checksum):
        raise ValueError("Checksum SHA-256 inválido.")

    filename = f"yellow_tripdata_{year}-{month:02d}.parquet"

    return str(
        PurePosixPath(
            "landing",
            "nyc_tlc",
            "yellow_taxi",
            f"year={year}",
            f"month={month:02d}",
            f"sha256={checksum.lower()}",
            filename,
        )
    )
