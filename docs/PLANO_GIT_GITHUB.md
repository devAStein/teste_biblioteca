# Plano de Git e GitHub

## Objetivo

Demonstrar uso adequado de Git e GitHub por meio de commits claros, repositório
organizado, guia de contribuição e fluxo com Pull Request.

## Configuração inicial do repositório

```bash
git init
git branch -M main
git add README.md .gitignore
git commit -m "docs: adiciona visão geral do projeto"
```

## Sequência recomendada de commits

| Ordem | Tipo | Mensagem sugerida | Arquivos principais |
|---:|---|---|---|
| 1 | docs | `docs: adiciona visão geral do projeto` | `README.md`, `.gitignore` |
| 2 | feat | `feat: implementa gerenciamento de documentos digitais` | `library_manager.py` |
| 3 | feat | `feat: adiciona interface de linha de comando` | `cli.py`, `app.py` |
| 4 | test | `test: cobre operações de arquivos e diretórios` | `tests/` |
| 5 | docs | `docs: adiciona guia de contribuição e pull request` | `CONTRIBUTING.md`, `.github/` |
| 6 | docs | `docs: adiciona manual, testes e feedbacks` | `docs/` |

## Envio para o GitHub

Crie o repositório no GitHub e execute:

```bash
git remote add origin https://github.com/SEU-USUARIO/biblioteca-digital-python.git
git push -u origin main
```

## Fluxo com branch e Pull Request

```bash
git checkout -b feature/melhoria-documentacao
# edite algum arquivo de documentação, por exemplo docs/RELATORIO_TESTES_FEEDBACK.md
git add docs/RELATORIO_TESTES_FEEDBACK.md
git commit -m "docs: atualiza feedback incorporado ao projeto"
git push origin feature/melhoria-documentacao
```

Depois, no GitHub, abra um Pull Request da branch
`feature/melhoria-documentacao` para a branch `main`.

## Configurações recomendadas no GitHub

1. Manter `README.md` na página inicial.
2. Manter `CONTRIBUTING.md` para orientar colaboração.
3. Manter `.github/pull_request_template.md` para padronizar PRs.
4. Criar branch secundária para demonstrar Pull Request.
5. Usar commits pequenos, objetivos e rastreáveis.

## Evidência esperada na entrega

Na entrega final, envie o link do GitHub e garanta que o professor consiga ver:

- Histórico com commits descritivos.
- Código-fonte completo.
- Testes automatizados.
- Documentação detalhada.
- Guia de contribuição.
- Pull Request aberto ou fechado, demonstrando colaboração.
