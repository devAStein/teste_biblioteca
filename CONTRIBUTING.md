# Guia de Contribuição

Este guia apresenta o fluxo de contribuição do projeto de Biblioteca Digital.
Ele foi criado para padronizar commits, pushes e pull requests.

## 1. Preparar o ambiente

Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/biblioteca-digital-python.git
cd biblioteca-digital-python
```

Execute os testes antes de iniciar alterações:

```bash
python -m unittest discover -s tests -v
```

## 2. Criar uma branch

Nunca desenvolva diretamente na branch `main`. Crie uma branch com nome claro:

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

Use mensagens claras, curtas e descritivas:

```bash
git commit -m "feat: adiciona cadastro de documentos"
git commit -m "fix: impede remoção da raiz da biblioteca"
git commit -m "test: cobre renomeação e remoção de documentos"
git commit -m "docs: atualiza relatório de testes e feedback"
```

Prefixos recomendados:

| Prefixo | Uso |
|---|---|
| `feat` | Nova funcionalidade |
| `fix` | Correção de erro |
| `docs` | Documentação |
| `test` | Testes |
| `refactor` | Melhoria interna sem mudar comportamento |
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

1. Acesse o repositório.
2. Clique em **Compare & pull request**.
3. Descreva o que foi alterado.
4. Informe como a alteração foi testada.
5. Relacione a alteração à necessidade da biblioteca.
6. Solicite revisão.

## 6. Critérios antes de aprovar o Pull Request

Antes de concluir um PR, confirme:

- [ ] O código executa sem erro.
- [ ] Os testes automatizados foram executados.
- [ ] A documentação foi atualizada quando necessário.
- [ ] A alteração resolve uma necessidade real do sistema.
- [ ] A mensagem dos commits é clara.

## 7. Comando de teste obrigatório

```bash
python -m unittest discover -s tests -v
```
