# Homologação — Business Analytics

Status: implementação entregue; execução pendente.

1. Executar Ruff e testes de integração com a fixture Spark compartilhada.
2. Executar notebook 16 sem reprocessamento concorrente da Gold.
3. Confirmar cinco meses, 24 horas de maio e reconciliação do volume mensal e horário.
4. Comparar total financeiro, viagens e elegibilidade com os CSVs da EDA da mesma versão.
5. Conferir cobertura dos 31 dias de maio em coverage.csv e daily.csv da EDA; presença de dias não prova completude.
6. Comparar resultados das consultas SQL com os CSVs do notebook.
7. Exportar evidências e registrar versão Delta, resultados e aprovação do CI.

Referência EDA: 16.185.487 viagens, US$ 450.571.438,91; maio: 3.513.577 viagens,
3.411.840 elegíveis para passageiros e 4.636.014 passageiros. Divergências exigem investigação,
considerando possíveis alterações da Gold. As views são dinâmicas; a conferência de versão
não substitui snapshot fixado. Não publicar resultados antes da homologação.
