# Manifesto de ingestão

Executar notebook 09 no Databricks após instalar a versão atualizada do projeto.
Confirme a chave da evidência no R2. Apenas JSONs e HEAD são consultados.
A integridade dos bytes será verificada novamente no staging da Bronze.

O registro é idempotente por dataset, competência e SHA-256. A seleção é explícita,
separada da publicação efetiva na Bronze. REGISTERED não significa ingerido.
Executar com escritor único; não há garantia de exclusão mútua concorrente.
Se existir tabela legada, o código interrompe sem apagar dados. Faça backup e
migração explícita; se comprovadamente vazia, pode renomeá-la antes de executar.

A próxima etapa implementará RUNNING/SUCCEEDED/FAILED, reconciliação, tentativas,
recuperação de falhas e replaceWhere. Não há transação entre Manifest e Bronze.
