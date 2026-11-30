"""Histórico de tentativas Silver; publicação não é multitransacional."""


def start_run(spark, table, run_id, month, batch):
    """Registra tentativa antes da escrita."""
    spark.sql(
        f"""
        CREATE TABLE IF NOT EXISTS {table} (
            run_id STRING,
            source_month DATE,
            batch_id STRING,
            status STRING,
            started_at TIMESTAMP,
            finished_at TIMESTAMP,
            records_read BIGINT,
            records_written BIGINT,
            records_rejected BIGINT
        )
        USING DELTA
        """
    )
    spark.sql(
        f"""
        INSERT INTO {table}
        VALUES (
            '{run_id}',
            DATE '{month}',
            '{batch}',
            'RUNNING',
            current_timestamp(),
            NULL,
            NULL,
            NULL,
            NULL
        )
        """
    )


def finish_run(spark, table, run_id, status, counts=None):
    """Finaliza tentativa com contagens quando disponíveis."""
    read, written, rejected = counts or ("NULL", "NULL", "NULL")
    spark.sql(
        f"""
        UPDATE {table}
        SET
            status = '{status}',
            finished_at = current_timestamp(),
            records_read = {read},
            records_written = {written},
            records_rejected = {rejected}
        WHERE run_id = '{run_id}'
        """
    )
