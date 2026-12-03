# Integração da documentação EDA

Extrair o pacote na raiz do repositório após conferir `git status`. Nenhum arquivo de código é alterado. Os documentos são novos; verificar colisões antes de extrair. Adicionar ao `analysis/README.md` existente um link `[Relatório da EDA](exploratory/README.md)` e ao índice ADR o ADR-029 após confirmar numeração. Atualizar o procedimento de validação existente com link para `eda-results-validation.md`. Não substituir os índices atuais automaticamente.

Sugestão de commit: `docs: consolidar resultados e evidências da análise exploratória`.

Não mover a tag já criada. A documentação deve ser integrada por PR e CI conforme política do projeto. Business Analytics permanece pendente.
