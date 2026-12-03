# Validação das evidências Cloudflare R2 — FIN-003

Data da exportação informada no nome do ZIP: 03/12/2026.

## Resultado

O ZIP original passou na verificação CRC; oito JSONs foram lidos e preservados byte a byte. Os dois profiles completos registram 16.186.386 linhas em cinco competências, sem erros. A comparação direta dos oito campos estruturais por competência (object_key, sha256, file_size_bytes, record_count, row_group_count, parquet_fields, arrow_fields, spark_fields) confirmou 40/40 igualdades. Os três relatórios Landing coincidem em chave, checksum e tamanho por mês: cinco uploads iniciais e dez ocorrências IGNORADO nas outras execuções, sem erros. O relatório v1.1.0 referencia os dois profiles recuperados; 40/40 checks registrados, nenhuma ocorrência de coluna ausente, inesperada, colisão ou incompatibilidade; 126 ocorrências de conversão (63 por ambiente). Status histórico REVISAR CONVERSÕES preservado. A versão v1.0.0 registra BLOQUEADO e oito ocorrências de cada tipo de divergência de coluna.

## Mapeamento

Destinos relativos a docs/validation/evidence/.

| Origem R2 | Destino | Status original |
|---|---|---|
| `monitoring/contract-validation/fab78f753cb642c08bd132b939b651ef.json` | `contracts/contract-validation-v1.1.0.json` | EQUIVALENTE |
| `monitoring/ingestion/4ffb451c75104a94bda97ddaca2eda90.json` | `ingestion/landing/4ffb451c75104a94bda97ddaca2eda90.json` | APROVADO |
| `monitoring/ingestion/53d07d0d25c742dc94d75d6ac43c44bc.json` | `ingestion/landing/53d07d0d25c742dc94d75d6ac43c44bc.json` | Sem status global |
| `monitoring/ingestion/a83d60e9009146bd9906fdc609b378cc.json` | `ingestion/landing/a83d60e9009146bd9906fdc609b378cc.json` | Sem status global |
| `monitoring/profiling/0322c988f4954dac84109a5f68779306.json` | `profiling/databricks/0322c988f4954dac84109a5f68779306.json` | REVISÃO NECESSÁRIA |
| `monitoring/profiling/88b3effc8a1e4d7fbc636a206cad651d.json` | `profiling/local/88b3effc8a1e4d7fbc636a206cad651d.json` | REVISÃO NECESSÁRIA |
| `monitoring/profiling/d952ce641e144431a9c5924b43a848a6.json` | `profiling/historical/d952ce641e144431a9c5924b43a848a6.json` | INCOMPLETO |
| `monitoring/profiling-comparison/e63255c4269e4ebc8fdc7417fa3dbbc1.json` | `profiling/comparison/e63255c4269e4ebc8fdc7417fa3dbbc1.json` | EQUIVALENTE |

## Encerramento

A recuperação e validação estrutural dos relatórios R2 está concluída. Considerando as evidências Databricks anteriormente analisadas, FIN-003 pode ser encerrado após integração e conferência dos arquivos no repositório. FIN-002 permanece separado. Não houve consulta direta ao bucket ou às tabelas Delta, recálculo dos hashes dos Parquet originais nem validação de todos os valores individuais. Os checksums deste pacote cobrem os JSONs exportados, não os Parquet. O relatório histórico incompleto deve ser preservado como histórico, não como evidência de sucesso.

Executar na raiz do repositório (Git Bash):

```bash
sha256sum -c docs/validation/evidence/SHA256SUMS-R2.txt
```

Antes de copiar, comparar o relatório de contrato já existente com o SHA-256 do pacote e não sobrescrever divergências sem revisão. Revisar informações operacionais antes de publicar. Atualizar os índices e o checklist de release após integração.
