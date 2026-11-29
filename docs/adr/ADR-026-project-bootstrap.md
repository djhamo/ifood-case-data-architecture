# ADR-026 — Project Bootstrap e empacotamento

## Status

Proposto — homologação pendente.

## Contexto

Imports src e recursos YAML dependem do diretório de trabalho.

## Decisão

Instalar pacote via setuptools, preservar namespace src, distribuir config YAML via importlib.resources e centralizar ProjectContext, logs e inicialização seletiva das factories.

## Alternativas consideradas

- sys.path em cada notebook.
- PYTHONPATH global.
- apenas busca centralizada de raiz.

## Justificativa e consequências positivas

Imports independentes do diretório e notebooks focados em negócio.

## Limitações e consequências negativas

Instalação Databricks pode ser por sessão; caminhos internos da Factory e precedência de configuração ainda precisam de revisão.

## Critérios de aceitação

Testar import fora do repo, recursos no wheel, Spark local e gerenciado, Storage sob demanda e notebooks sem sys.path manual.

## Evidências e homologação

Não há evidência suficiente nesta consolidação para declarar homologação integral.

## Dependências e relações

ADRs 011, 012, 013, 023, 025.
