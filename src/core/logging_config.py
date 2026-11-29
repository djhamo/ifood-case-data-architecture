"""Configuração centralizada dos logs da aplicação."""

import logging


def configure_logging(level: str = "INFO") -> None:
    """Configura o formato e o nível dos logs do projeto."""

    numeric_level = getattr(
        logging,
        level.upper(),
        None,
    )

    if not isinstance(numeric_level, int):
        raise ValueError(f"Nível de log inválido: {level}")

    logging.basicConfig(
        level=numeric_level,
        format=("%(asctime)s | %(levelname)s | %(name)s | %(message)s"),
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    logging.getLogger("src").setLevel(numeric_level)

    # Reduz mensagens excessivas das bibliotecas externas.
    logging.getLogger("boto3").setLevel(logging.WARNING)
    logging.getLogger("botocore").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("py4j").setLevel(logging.WARNING)
