# Registro de Git e GitHub

## Objetivo

Este documento registra como o versionamento do projeto foi organizado com Git e GitHub. A intenção foi manter um histórico compreensível, com commits separados por tipo de alteração e documentação de apoio para colaboração.

## Estrutura de versionamento

O projeto utiliza a branch principal `main`. As alterações foram organizadas em commits pequenos, separando documentação, funcionalidades, testes e ajustes de colaboração.

## Histórico de commits planejado

| Ordem | Tipo | Mensagem | Conteúdo principal |
|---:|---|---|---|
| 1 | docs | `docs: adiciona visão geral do projeto` | README, `.gitignore` e estrutura inicial. |
| 2 | feat | `feat: implementa gerenciamento de documentos digitais` | Classe principal de gerenciamento de arquivos e diretórios. |
| 3 | feat | `feat: adiciona interface de linha de comando` | Menu interativo e ponto de entrada da aplicação. |
| 4 | test | `test: cobre operações de arquivos e diretórios` | Testes automatizados com `unittest`. |
| 5 | docs | `docs: adiciona guia de contribuição e pull request` | Guia de contribuição e modelo de Pull Request. |
| 6 | docs | `docs: adiciona manual, testes e feedbacks` | Manual do usuário, relatório de testes e registro de feedback. |

## Envio para o GitHub

O projeto deve ser enviado para um repositório remoto com a branch `main`.

Comandos utilizados no fluxo local:

```bash
git remote add origin <url-do-repositorio>
git push -u origin main
```

## Fluxo com branch e Pull Request

Para registrar uma melhoria sem alterar diretamente a branch principal, foi adotado o fluxo com branch secundária:

```bash
git checkout -b docs/revisao-final
git add README.md docs/RELATORIO_TESTES_FEEDBACK.md
git commit -m "docs: revisa documentação final do projeto"
git push -u origin docs/revisao-final
```

Depois do push, a alteração pode ser revisada no GitHub por meio de um Pull Request para a branch `main`.

## Arquivos de apoio à colaboração

O repositório inclui:

- `CONTRIBUTING.md`, com orientações para branches, commits, testes e Pull Requests;
- `.github/pull_request_template.md`, com checklist para revisão das alterações;
- `README.md`, com visão geral, execução e estrutura do sistema.

## Evidências esperadas no repositório

Ao final, o repositório deve apresentar:

- histórico de commits descritivos;
- código-fonte completo;
- testes automatizados;
- documentação do sistema;
- guia de contribuição;
- pelo menos um Pull Request criado para demonstrar o fluxo de colaboração.
