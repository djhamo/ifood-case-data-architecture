"""Inicialização do cliente de armazenamento de objetos."""

import logging
import os

import boto3
from botocore.config import Config
from dotenv import load_dotenv

LOGGER = logging.getLogger(__name__)


def get_storage_client():
    """
    Inicializa um cliente compatível com a API S3.

    As configurações e credenciais são obtidas
    por meio das variáveis de ambiente.
    """

    load_dotenv(override=False)

    endpoint_url = os.getenv("STORAGE_ENDPOINT_URL")
    region = os.getenv("STORAGE_REGION", "auto")
    bucket = os.getenv("STORAGE_BUCKET")

    if not bucket:
        raise ValueError("A variável STORAGE_BUCKET não foi configurada.")

    config = Config(
        signature_version="s3v4",
        connect_timeout=10,
        read_timeout=60,
        retries={
            "max_attempts": 3,
            "mode": "standard",
        },
        s3={
            "addressing_style": "path",
        },
    )

    client = boto3.client(
        service_name="s3",
        endpoint_url=endpoint_url or None,
        region_name=region,
        config=config,
    )

    LOGGER.info("Cliente de armazenamento inicializado.")

    LOGGER.info(
        "Bucket configurado: %s",
        bucket,
    )

    return client
