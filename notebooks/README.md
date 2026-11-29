# Substituição dos notebooks

Faça backup da pasta notebooks atual e copie os 11 arquivos para uma pasta notebooks limpa. Não apague evidências históricas.

Pré-requisitos: pacote instalado no kernel, Bootstrap, factories, contrato em src.utils.data_contract (ajuste o import se necessário), source_profiler refatorado e landing_ingestion.py da etapa anterior. No Databricks a instalação pode ser por notebook; execute %pip install -e .. e reinicie Python quando necessário.

Execute 00 a 08 em ordem, respeitando a homologação em ambos os ambientes. 07 exige chaves dos relatórios. 08 é validação sintética, não aprovação automática. 09 cria somente a estrutura do manifesto no Databricks; 10 verifica pré-requisitos e bloqueia publicação até implementação definitiva. 01 e 02 são testes de fumaça, não substituem evidências anteriores.

Validação realizada: formato nbformat e compilação das células Python; sem execução Spark ou R2.
