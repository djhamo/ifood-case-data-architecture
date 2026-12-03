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

## Homologação RC2 e FIN-011 — 03/12/2026

Esta atualização complementa os registros históricos, sem substituí-los.

| Achado | Parecer atual |
|---|---|
| FIN-001 | Documentação consolidada no snapshot; integração final a confirmar |
| FIN-002 | Contrato v1.1.0 formalmente aceito com ressalvas |
| FIN-003 | R2 8/8 no Windows, conforme logs; revisão de credenciais e permissões pendente |
| FIN-004 | Versão 1.0.0 configurada; publicação pendente |
| FIN-005 | Guias removidos no snapshot; confirmar Git remoto |
| FIN-006 | pip check aprovado e pins boto3 1.44.13 e databricks-sdk 0.171.0 confirmados pelo responsável |
| FIN-007 | CI final pendente |
| FIN-008 | 29 ADRs formalmente aceitos com ressalvas; integração final a confirmar |
| FIN-009 | Limitações aceitas e documentadas |
| FIN-010 | Reconciliação aprovada: 87 testes, 0 falhas, erros ou ignorados; causa histórica não demonstrada |
| FIN-011 | Correção validada em Git temporário; encerramento condicionado à validação no Windows e CI |

Pytest RC2: 61,244 s; XML original preservado em `docs/validation/evidence/ci/rc2-pytest-20261203_161845.xml`. Ruff lint aprovado e 54 arquivos formatados, conforme logs do responsável.

FIN-011: 16 CSVs e 2 JSONs recuperáveis por CRLF para LF, comprovado pelos hashes. Em cópia RC2, reproduzimos 18 divergências com Git core.autocrlf=true, restauramos os bytes e verificamos 34/34 no diretório, índice e novo worktree. Evidência: `docs/validation/evidence/fin011/snapshot-validation.json`. O teste foi realizado em Linux, em repositório temporário contendo os artefatos verificados, não no Git remoto. Não foram reexecutados pipelines nem alterados manifestos.

Publicação bloqueada até validação local, revisão de credenciais, integração documental e CI aprovado no commit final da main.

## Parecer de encerramento — 03/12/2026

Esta seção prevalece sobre os estados históricos, que permanecem preservados.

| Achado | Parecer |
|---|---|
| FIN-001 | Documentação consolidada neste pacote; integração final pendente |
| FIN-002 | Aceite formal do contrato v1.1.0 com ressalvas |
| FIN-003 | Integridade R2 8/8; revisão remota de credenciais e permissões pendente |
| FIN-004 | Versão 1.0.0 configurada; publicação pendente |
| FIN-005 | Guias removidos no snapshot; confirmar no Git final |
| FIN-006 | Homologação local: pip check, pins e 87 testes aprovados |
| FIN-007 | CI do SHA final pendente |
| FIN-008 | 29 ADRs aceitos com ressalvas |
| FIN-009 | Limitações arquiteturais aceitas e documentadas |
| FIN-010 | Reconciliação encerrada: 87/87; causa histórica não demonstrada |
| FIN-011 | Encerrado tecnicamente: 102/102 verificações no Windows, commit e1e3d22 publicado conforme logs |

Evidências: XML RC2 original; logs do responsável de 03/12/2026 (Ruff, pip check, versões, 34/34 no diretório, índice e worktree); revisão estática do snapshot em `docs/validation/credential-review.md`. O commit e1e3d22 identifica a correção FIN-011, não o futuro commit documental. Nenhuma aprovação remota presumida.

Publicação condicionada à revisão de histórico e permissões, integração documental, CI do SHA final da release e da main, e confirmação de acesso do avaliador.
