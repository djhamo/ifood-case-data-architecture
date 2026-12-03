# Checklist de release 1.0.0

- [x] Resultados analíticos documentados e reconciliados.
- [x] XML local registra 87 testes aprovados.
- [ ] Aplicar patch e remover guias temporários.
- [x] Recuperar evidências operacionais R2 e Databricks.
- [ ] Confirmar integração, checksums e revisão de secrets.
- [x] Registrar aceite formal do contrato v1.1.0 (03/12/2026).
- [ ] Aplicar YAML aprovado e validar testes pós-aceite.
- [ ] Registrar aceite dos ADRs com responsável/data.
- [ ] Registrar versões reais de boto3 e databricks-sdk; fixar após validação.
- [ ] Executar Ruff, Pytest, verificação de dependências e CI do candidato.
- [ ] Comparar SQL independente com CSVs, registrar versão Delta e cobertura.
- [ ] Revisar links, permissões, dependências e credenciais no histórico Git.
- [ ] Aprovar PR, merge, tag e GitHub Release.
- [ ] Conferir acesso do avaliador e enviar link.

Responsável: a preencher. Data de aceite: a preencher. SHA do commit: a preencher. URL CI: a preencher. Ressalvas aceitas: a preencher.

Aceite contratual não equivale ao aceite da release.

## Checklist vigente RC2 (substitui os estados anteriores)

- [x] Aceites formais do contrato e dos 29 ADRs.
- [x] Preparar correções e validar hashes R2 no conjunto virtual.
- [ ] Aplicar pacote e conferir diferenças locais.
- [ ] Remover guias temporários após revisão.
- [ ] Validar 8/8 hashes R2 no checkout.
- [ ] Instalar dependências fixadas em venv limpa; pip check, Ruff e Pytest.
- [ ] Reconciliar FIN-010 e registrar novo XML sem substituir históricos.
- [ ] Revisar credenciais, permissões e evidências antes de publicar.
- [ ] Aprovar CI do SHA final, PR, merge, tag e release.
- [ ] Conferir acesso do avaliador.
