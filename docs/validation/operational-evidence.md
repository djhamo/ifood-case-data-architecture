# Recuperação de evidências operacionais

Não reprocessar dados para recuperar relatórios. Na raiz, com credenciais locais autorizadas e destino novo:

```powershell
python -m scripts.export_evidence data/audit-r2-final
```

Localizar JSONs em `monitoring/profiling/`, `monitoring/profiling-comparison/`, `monitoring/contract-validation/` e `monitoring/ingestion/`. IDs esperados dos profiles: `88b3effc8a1e4d7fbc636a206cad651d` e `0322c988f4954dac84109a5f68779306`; validação `fab78f753cb642c08bd132b939b651ef`. Confirmar IDs internos, cinco competências, contagens e checksums. Preservar o profile histórico incompleto.

No Databricks, em janela sem escrita concorrente:

```python
from pathlib import Path
from uuid import uuid4
from scripts.export_evidence import export_databricks

destination = Path("/Volumes/ifood_case/analytics/eda_results") / f"release_{uuid4().hex}"
export_databricks(spark, destination, catalog="ifood_case")
print(destination)
```

Exporta ingestion_manifest (inclui estado Bronze), pipeline_runs (Silver), gold_pipeline_runs e data_quality_results. Limite 10.000 registros por tabela; se excedido, definir recorte documentado, nunca truncar silenciosamente. Baixar os CSVs via interface autorizada. Revisar caminhos, mensagens de erro e dados sensíveis. Copiar apenas evidências pertinentes para `docs/validation/evidence/{profiling,ingestion,bronze,silver,gold,ci}`; manifesto pode ficar em ingestion e ser referenciado pela Bronze. Registrar origem, data, filtros, SHA-256 e versão Delta quando disponível. Não tratar exportações como snapshot multi-tabela.

CI: baixar JUnit dos dois jobs do GitHub Actions e registrar URL, SHA, data e status. Evidências locais: recuperar logs históricos se disponíveis, sem fabricar. Para SQL independente, executar arquivos de `analysis/business/`, comparar as cinco competências e 24 horas com CSVs e registrar diferenças; conferir dias observados na fato. Não substituir evidências históricas.

## Situação em 03/12/2026

Oito JSONs R2 e quatro CSVs Databricks recuperados. [Validação R2](r2-evidence-validation.md) e [aceite contratual](contract-acceptance.md). FIN-003 aguarda confirmação de integração e revisão de secrets.
