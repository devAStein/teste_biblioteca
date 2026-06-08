# Guia de Contribuição

Este guia descreve o fluxo adotado para manter o projeto organizado no Git e no GitHub.

## 1. Preparar o ambiente

Clone o repositório e entre na pasta do projeto:

```bash
git clone <url-do-repositorio>
cd biblioteca-digital-python
```

Antes de iniciar uma alteração, execute os testes:

```bash
python -m unittest discover -s tests -v
```

## 2. Criar uma branch

Evite desenvolver diretamente na branch `main`. Para cada alteração, crie uma branch com nome claro:

```bash
git checkout -b feature/nome-da-funcionalidade
```

Exemplos:

```bash
git checkout -b feature/listagem-documentos
git checkout -b fix/validacao-caminhos
git checkout -b docs/relatorio-testes
```

## 3. Padrão de commits

As mensagens de commit devem ser curtas e descritivas.

Exemplos:

```bash
git commit -m "feat: adiciona cadastro de documentos"
git commit -m "fix: impede remoção da raiz da biblioteca"
git commit -m "test: cobre renomeação e remoção de documentos"
git commit -m "docs: atualiza relatório de testes e feedback"
```

Prefixos utilizados:

| Prefixo | Uso |
|---|---|
| `feat` | Nova funcionalidade |
| `fix` | Correção de erro |
| `docs` | Documentação |
| `test` | Testes |
| `refactor` | Melhoria interna sem alterar comportamento |
| `chore` | Configurações e tarefas auxiliares |

## 4. Enviar alterações para o GitHub

```bash
git push origin nome-da-branch
```

Exemplo:

```bash
git push origin feature/listagem-documentos
```

## 5. Abrir Pull Request

No GitHub:

1. acesse o repositório;
2. clique em **Compare & pull request**;
3. descreva o que foi alterado;
4. informe como a alteração foi testada;
5. relacione a alteração à necessidade do sistema;
6. solicite revisão ou conclua o merge após a conferência.

## 6. Checklist antes de concluir um Pull Request

Antes de concluir um PR, confirme:

- [ ] O código executa sem erro.
- [ ] Os testes automatizados foram executados.
- [ ] A documentação foi atualizada quando necessário.
- [ ] A alteração resolve uma necessidade do sistema.
- [ ] A mensagem dos commits é clara.

## 7. Comando de teste

```bash
python -m unittest discover -s tests -v
```
