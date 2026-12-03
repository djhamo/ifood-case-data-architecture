# ADR-026 — Inicialização centralizada e empacotamento do projeto

## Status

Accepted — aceite formal em 03/12/2026 (release v1.0.0).

## Contexto

Os notebooks do projeto apresentavam dependência da localização física do repositório, exigindo manipulação do sys.path, identificação manual de diretórios e repetição das configurações de ambiente.

Essa abordagem aumentava a complexidade da execução híbrida entre Windows e Databricks.

## Decisão

Transformar o projeto em um pacote Python instalável e implementar um componente centralizado denominado Project Bootstrap.

O Bootstrap será responsável pela identificação do ambiente, carregamento das configurações, configuração dos logs e inicialização seletiva dos recursos necessários.

Os arquivos YAML serão distribuídos como recursos do pacote Python e acessados por meio de importlib.resources.

A Spark Session Factory e a Storage Factory continuarão responsáveis pela inicialização de seus respectivos recursos.

## Alternativas consideradas

- Manter a inicialização individual dos notebooks.
- Centralizar apenas a localização da raiz do repositório.
- Configurar globalmente a variável PYTHONPATH.
- Empacotar o projeto e implementar um Bootstrap centralizado.

## Justificativa

O empacotamento elimina a dependência do diretório de trabalho para importação dos módulos e acesso aos recursos internos.

A centralização da inicialização reduz duplicidades, melhora a manutenção e favorece a portabilidade entre ambientes.

## Consequências positivas

- Redução do código de infraestrutura nos notebooks.
- Padronização das configurações e dos logs.
- Inicialização seletiva dos recursos.
- Maior facilidade para testes automatizados.
- Possibilidade de distribuição por pacotes Wheel.
- Melhor integração com processos de CI/CD.

## Limitações

- O pacote precisa estar instalado no ambiente de execução.
- A instalação no Databricks pode possuir escopo restrito à sessão ou ao notebook.
- Credenciais e configurações sensíveis permanecem externas ao pacote.
- O acesso ao Object Storage depende da conectividade e das permissões do ambiente.
- A instalação do pacote não elimina eventuais dependências de caminhos físicos internas às bibliotecas de processamento.

## Critérios de aceitação

- Importar os módulos independentemente do diretório de trabalho.
- Carregar os contratos e configurações YAML sem caminhos absolutos.
- Inicializar a sessão Spark local por meio da Factory.
- Reutilizar a sessão gerenciada do Databricks.
- Inicializar o cliente de armazenamento sob demanda.
- Aprovar os testes automatizados.
- Refatorar os notebooks sem manipulação manual do sys.path.


## Revisão de rastreabilidade — 03/12/2026

Status anterior: Implementado; execução reportada. Evidências históricas e aceite formal a consolidar.

Decisão aceita pelo responsável do projeto, com as ressalvas registradas. Bootstrap e pacote; instalação limpa final pendente.

Código: `src/core/bootstrap.py`, `src/core/context.py`

Testes relacionados (não reexecutados): `tests/unit/test_bootstrap.py`, `tests/integration/test_bootstrap_environment.py`

Evidência relacionada: `docs/validation/evidence/ci/business-analytics-pytest.xml`.

O aceite não equivale a homologação integral da implementação nem a prontidão de produção.
