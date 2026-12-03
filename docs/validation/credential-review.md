# Revisão de credenciais e permissões — 03/12/2026

Base: RC2 integrado + pacote FIN-011 condicional (overlay local, não clone remoto). 229 arquivos, 213 decodificáveis como UTF-8. Busca heurística por formatos AWS, GitHub, Databricks, chave privada e URL com credenciais: 0 ocorrências. Não é scanner abrangente nem prova de ausência de segredos.

- `.env.example`: campos de credenciais vazios; `.env.spark.example`: configurações e caminhos locais de exemplo.
- `.gitignore`: exclui `.env`, `.env.*` (exceto exemplos), `.databrickscfg`, `*.pem`, `*.key`, `data/`, `.venv/`. Não protege arquivos já rastreados.
- `src/core/secrets.py`: dotenv sem sobrescrever variáveis existentes; Databricks Secret Scope via SDK; logs de nomes, não valores, nesse módulo.
- CI: `permissions: contents: read`; sem referência explícita a secrets no workflow inspecionado.
- Pendências: histórico Git completo, tokens de R2 restritos ao bucket e operações necessárias, acesso público desativado, ACL do scope e privilégios Unity Catalog, acesso do avaliador e proteção de branches no GitHub. Confirmar sem divulgar valores.

## Aceite operacional (preencher após revisão)

- [ ] Histórico Git verificado com scanner de segredos com saída redigida.
- [ ] R2 privado e credencial de escopo mínimo.
- [ ] Databricks scope e Unity Catalog com privilégios mínimos.
- [ ] GitHub: acesso do avaliador e proteção de branches conferidos.
- [ ] Ocorrências reais tratadas com revogação/rotação quando necessário.

Responsável, data, SHA completo e referências de evidências: pendentes.
