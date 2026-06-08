# Sistema de Gerenciamento de Biblioteca Digital em Python

Sistema de linha de comando desenvolvido para uma biblioteca universitária que
precisa organizar documentos digitais, como artigos, teses e livros, reduzindo o
controle manual e o risco de erro operacional.

## Objetivo da solução

O sistema permite cadastrar, consultar, abrir, ler, criar, renomear e remover
arquivos digitais, além de listar, criar e remover diretórios internos da
biblioteca. Os documentos são organizados automaticamente por tipo de arquivo e
ano de publicação.

Estrutura adotada:

```text
biblioteca/
├── pdf/
│   └── 2024/
│       └── artigo_cientifico.pdf
├── epub/
│   └── 2023/
│       └── livro_digital.epub
└── txt/
    └── 2025/
        └── resumo_de_pesquisa.txt
```

## Funcionalidades implementadas

| Funcionalidade | Situação | Descrição |
|---|---:|---|
| Listar documentos | Implementada | Lista todos os documentos agrupados por tipo e ano. |
| Adicionar documento | Implementada | Copia arquivo externo para a biblioteca e organiza por extensão/ano. |
| Criar documento textual | Implementada | Cria arquivos `.txt`, `.md`, `.csv` ou `.json`. |
| Ler documento | Implementada | Lê conteúdo textual e apresenta resumo seguro para binários. |
| Abrir documento | Implementada | Abre o arquivo no aplicativo padrão do sistema operacional. |
| Renomear documento | Implementada | Renomeia mantendo o arquivo no mesmo diretório. |
| Remover documento | Implementada | Remove arquivo mediante confirmação no menu. |
| Criar diretório | Implementada | Cria diretórios internos da biblioteca. |
| Listar diretórios | Implementada | Lista diretórios existentes na árvore da biblioteca. |
| Remover diretório | Implementada | Remove diretórios vazios ou com conteúdo, quando confirmado. |
| Validação de caminhos | Implementada | Bloqueia acesso fora da pasta da biblioteca. |
| Testes automatizados | Implementada | Testes com `unittest`, usando diretórios temporários. |

## Tecnologias utilizadas

- Python 3.10 ou superior
- Biblioteca padrão do Python:
  - `pathlib`
  - `shutil`
  - `webbrowser`
  - `dataclasses`
  - `unittest`
  - `tempfile`

O projeto não depende de pacotes externos para funcionar.

## Como executar

No terminal, dentro da pasta do projeto:

```bash
python app.py
```

Será exibido o menu:

```text
1  - Listar documentos por tipo e ano
2  - Adicionar documento existente
3  - Criar documento textual
4  - Ler documento
5  - Abrir documento
6  - Renomear documento
7  - Remover documento
8  - Criar diretório
9  - Listar diretórios
10 - Remover diretório
0  - Sair
```

## Exemplo de uso

### Criar documento textual

1. Execute `python app.py`.
2. Escolha a opção `3`.
3. Informe:
   - Título: `Resumo de Pesquisa`
   - Extensão: `.txt`
   - Ano: `2025`
   - Conteúdo: texto do documento
   - Finalize com `FIM`

Resultado esperado:

```text
biblioteca/txt/2025/resumo_de_pesquisa.txt
```

### Adicionar documento existente

1. Execute `python app.py`.
2. Escolha a opção `2`.
3. Informe o caminho do arquivo de origem.
4. Informe o ano de publicação.
5. Informe um novo nome, se desejar.

O arquivo será copiado para a biblioteca, sem apagar o arquivo original.

## Como executar os testes

```bash
python -m unittest discover -s tests -v
```

Resultado esperado:

```text
Ran 10 tests
OK
```

## Organização do código

```text
biblioteca_digital_python/
├── app.py
├── biblioteca_digital/
│   ├── __init__.py
│   ├── cli.py
│   └── library_manager.py
├── biblioteca/
│   └── .gitkeep
├── docs/
│   ├── MANUAL_USUARIO.md
│   ├── PLANO_GIT_GITHUB.md
│   └── RELATORIO_TESTES_FEEDBACK.md
├── exemplos/
│   └── documentos_origem/
├── tests/
│   └── test_library_manager.py
├── .github/
│   └── pull_request_template.md
├── .gitignore
├── CONTRIBUTING.md
└── README.md
```

## Decisões técnicas

1. **Separação entre regra de negócio e interface**  
   A classe `DigitalLibrary` concentra as regras do sistema. O arquivo `cli.py`
   apenas executa o menu e chama os métodos da classe.

2. **Uso de `pathlib`**  
   A manipulação de caminhos usa `pathlib`, deixando o código mais legível e
   compatível com Windows, Linux e macOS.

3. **Organização automática por tipo e ano**  
   Ao adicionar ou criar documentos, o sistema monta automaticamente a estrutura
   `tipo/ano/nome_do_arquivo`.

4. **Prevenção de acesso indevido**  
   O método interno `_resolve_inside_library` impede caminhos como
   `../arquivo.txt`, evitando manipulação fora da pasta da biblioteca.

5. **Sem dependências externas**  
   A escolha pela biblioteca padrão simplifica a execução pelo avaliador.

## Configuração recomendada no GitHub

Para demonstrar domínio de Git e GitHub, configure o repositório desta forma:

1. Crie o repositório no GitHub com o nome `biblioteca-digital-python`.
2. Envie o código para a branch `main`.
3. Crie uma branch de desenvolvimento, por exemplo:

```bash
git checkout -b feature/interface-cli
```

4. Faça commits claros e descritivos.
5. Abra um Pull Request para a `main`.
6. Use o arquivo `.github/pull_request_template.md` como modelo do PR.
7. Mantenha o arquivo `CONTRIBUTING.md` no repositório.

## Sugestão de commits

```bash
git add README.md .gitignore
git commit -m "docs: adiciona visão geral do projeto"

git add biblioteca_digital/library_manager.py biblioteca_digital/__init__.py
git commit -m "feat: implementa gerenciamento de documentos digitais"

git add biblioteca_digital/cli.py app.py
git commit -m "feat: adiciona interface de linha de comando"

git add tests/test_library_manager.py
git commit -m "test: cobre operações de arquivos e diretórios"

git add CONTRIBUTING.md .github/pull_request_template.md
git commit -m "docs: adiciona guia de contribuição e pull request"

git add docs/
git commit -m "docs: adiciona manual, testes e feedbacks"
```

## Autor

Projeto acadêmico desenvolvido para a atividade Hora da Prática 2 da disciplina
Programação para Ciência de Dados.
