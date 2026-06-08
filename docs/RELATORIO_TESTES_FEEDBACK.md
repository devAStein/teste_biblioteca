# Relatório de Testes e Feedback

## 1. Objetivo do relatório

Este relatório registra os testes realizados no Sistema de Gerenciamento de Biblioteca Digital e apresenta os feedbacks considerados durante a validação do cenário proposto.

O foco da validação foi verificar se o sistema atende às operações principais de manipulação de arquivos e diretórios: criar, adicionar, listar, ler, abrir, renomear e remover documentos, além de criar, listar e remover diretórios.

## 2. Estratégia de testes

Foram utilizados testes automatizados com `unittest`, recurso da biblioteca padrão do Python. Os testes criam diretórios temporários para não alterar arquivos reais da biblioteca durante a execução.

Comando utilizado:

```bash
python -m unittest discover -s tests -v
```

## 3. Casos de teste automatizados

| Caso | Objetivo | Resultado esperado |
|---:|---|---|
| CT-01 | Adicionar documento existente | Documento copiado para `tipo/ano/nome`. |
| CT-02 | Criar e ler documento textual | Conteúdo retornado corretamente. |
| CT-03 | Listar documentos agrupados | Agrupamento por tipo e ano. |
| CT-04 | Renomear documento | Arquivo antigo deixa de existir e novo passa a existir. |
| CT-05 | Remover documento | Arquivo removido da biblioteca. |
| CT-06 | Criar, listar e remover diretório | Diretório criado, listado e removido. |
| CT-07 | Validar ano inválido | Sistema bloqueia ano diferente de quatro dígitos. |
| CT-08 | Bloquear caminho externo | Sistema impede `../arquivo.txt`. |
| CT-09 | Remover documento inexistente | Sistema retorna erro controlado. |
| CT-10 | Ler arquivo binário | Sistema retorna resumo seguro do arquivo. |

## 4. Resultado dos testes

Resultado obtido na execução local:

```text
test_add_document_organizes_by_type_and_year ... ok
test_binary_document_read_returns_summary ... ok
test_create_and_read_text_document ... ok
test_create_list_and_remove_directory ... ok
test_invalid_year_raises_error ... ok
test_list_grouped_by_type_and_year ... ok
test_prevent_path_traversal_outside_library ... ok
test_remove_document ... ok
test_remove_missing_document_raises_error ... ok
test_rename_document ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.0s

OK
```

## 5. Testes manuais recomendados

| Teste manual | Procedimento | Resultado esperado |
|---|---|---|
| Abrir documento | Menu opção `5` | Arquivo aberto no aplicativo padrão. |
| Remover documento com confirmação incorreta | Menu opção `7`, digitar algo diferente de `SIM` | Remoção cancelada. |
| Remover diretório com conteúdo | Menu opção `10`, responder `s` para remover conteúdo interno | Diretório e conteúdo removidos. |
| Adicionar PDF/ePUB | Menu opção `2` | Arquivo organizado por extensão e ano. |

## 6. Feedbacks considerados e melhorias incorporadas

| Feedback considerado | Análise | Ação incorporada |
|---|---|---|
| Localizar documentos por tipo e ano precisa ser simples. | A organização manual dificulta a consulta quando há muitos arquivos. | Implementado agrupamento automático por extensão e ano de publicação. |
| A remoção de arquivos precisa ter uma confirmação clara. | Remover documentos sem confirmação aumenta o risco de perda de dados. | A interface exige confirmação digitando `SIM` antes de remover documentos e diretórios. |
| Nomes com acentos, espaços e caracteres especiais podem gerar inconsistências. | Nomes diferentes entre sistemas operacionais dificultam a manutenção da biblioteca. | Implementada normalização de nomes com letras minúsculas, sem acentos e com `_`. |
| PDF e ePUB não devem ser lidos como texto comum. | Esses formatos são binários e podem gerar erro em leitura direta. | A leitura de binários retorna um resumo seguro e orienta o uso da opção de abertura. |
| O sistema não deve acessar arquivos fora da biblioteca. | Caminhos externos representam risco de alteração ou exclusão indevida. | Implementada validação contra path traversal, bloqueando caminhos como `../`. |

## 7. Conclusão

Os testes cobrem as operações principais do sistema e confirmam que as funcionalidades centrais estão operando corretamente. O projeto também inclui confirmações de segurança, validação de caminhos e organização automática dos documentos, o que torna a solução adequada para o cenário de gerenciamento de uma biblioteca digital universitária.


Revisão final realizada antes da entrega, considerando execução dos testes, documentação e aderência aos requisitos da atividade.