import pyarrow.parquet as pq

parquet = pq.ParquetFile(file_path)

metadata = parquet.metadata

print("Quantidade de registros:", metadata.num_rows)
print("Quantidade de colunas:", metadata.num_columns)
print("Quantidade de row groups:", metadata.num_row_groups)

print(parquet.schema)
print(parquet.schema_arrow)

parquet.close()
