# Publicação e entrega

Após checklist aprovado, abrir PR de `release/v1.0.0` para main. Confirmar CI no SHA final e verificar que a tag não existe. Após merge:

```powershell
git checkout main
git pull --ff-only origin main
git status
git tag -a v1.0.0 -m "Entrega final do desafio iFood Data Architecture"
git push origin v1.0.0
```

Criar GitHub Release vinculada à tag, incluir resumo e limitações. Não mover tags existentes. Conferir acesso do avaliador ao repositório privado ou publicar apenas se autorizado. Não incluir secrets, dados brutos ou credenciais.

Mensagem sugerida: Olá! Segue o repositório do desafio técnico Data Architecture: [inserir URL real]. A release v1.0.0 contém instruções de execução, arquitetura, testes, evidências e respostas às perguntas de negócio. Fico à disposição para apresentar as decisões e os trade-offs da solução.
