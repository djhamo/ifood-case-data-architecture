"""Inspeção estrutural de arquivos Parquet sem materializar os registros."""

import hashlib
import logging
from pathlib import Path

LOGGER = logging.getLogger(__name__)


def sha256_file(path: Path) -> str:
    """Calcula o checksum por blocos, sem carregar o arquivo em memória."""
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def compare_columns(actual: list[str], expected: list[str]) -> dict:
    """Identifica diferenças exatas de nomes e ordem, inclusive capitalização."""
    return {
        'missing': sorted(set(expected) - set(actual)),
        'unexpected': sorted(set(actual) - set(expected)),
        'order_matches': actual == expected,
    }


def profile_file(path: Path, spark, contract: dict, month: str) -> dict:
    """Extrai metadados e compara a interpretação Spark com o destino Silver."""
    import pyarrow.parquet as pq

    LOGGER.info('Inspecionando competência %s: %s', month, path.name)
    parquet = pq.ParquetFile(path)
    try:
        metadata = parquet.metadata
        arrow_schema = parquet.schema_arrow
        physical = []
        for index in range(metadata.num_columns):
            column = parquet.schema.column(index)
            physical.append({
                'name': column.name,
                'path': column.path,
                'physical_type': column.physical_type,
                'logical_type': str(column.logical_type),
                'max_definition_level': column.max_definition_level,
            })
        arrow_fields = [
            {'name': field.name, 'type': str(field.type), 'nullable': field.nullable}
            for field in arrow_schema
        ]
        count = metadata.num_rows
        groups = metadata.num_row_groups
    finally:
        parquet.close()
    spark_path = str(path) if str(path).startswith('/Volumes/') else path.resolve().as_uri()
    schema = spark.read.parquet(spark_path).schema
    spark_fields = [
        {'name': field.name, 'type': field.dataType.simpleString(), 'nullable': field.nullable}
        for field in schema
    ]
    expected = {field['name']: field for field in contract['fields']}
    differences = compare_columns([field['name'] for field in arrow_fields], list(expected))
    required_missing = [name for name in differences['missing'] if expected[name]['required']]
    conversions = []
    for field in spark_fields:
        target = expected.get(field['name'])
        if target is None:
            continue
        target_type = target['type'].replace(' ', '').replace('integer', 'int')
        if field['type'] != target_type:
            conversions.append({'name': field['name'], 'source_type': field['type'],
                                'target_type': target_type, 'status': 'REVISAR'})
    return {
        'source_month': month, 'source_file': path.name,
        'file_size_bytes': path.stat().st_size, 'sha256': sha256_file(path),
        'record_count': count, 'row_group_count': groups,
        'parquet_fields': physical, 'arrow_fields': arrow_fields,
        'spark_fields': spark_fields, 'column_differences': differences,
        'required_missing': required_missing, 'target_type_differences': conversions,
        'spark_column_differences': compare_columns([f['name'] for f in spark_fields], list(expected)),
    }


def compare_months(profiles: list[dict]) -> list[dict]:
    """Compara cada competência bem-sucedida com a primeira disponível."""
    if not profiles:
        return []
    baseline = profiles[0]
    return [
        {'baseline': baseline['source_month'], 'source_month': item['source_month'],
         'arrow_schema_matches': item['arrow_fields'] == baseline['arrow_fields'],
         'parquet_schema_matches': item['parquet_fields'] == baseline['parquet_fields'],
         'spark_schema_matches': item['spark_fields'] == baseline['spark_fields']}
        for item in profiles
    ]
