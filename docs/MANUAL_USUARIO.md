# Manual do Usuário

## 1. Finalidade do sistema

O Sistema de Gerenciamento de Biblioteca Digital foi desenvolvido para apoiar
bibliotecários na organização de documentos digitais, como artigos, teses,
livros, relatórios e materiais acadêmicos.

A solução reduz o controle manual porque cria uma estrutura padronizada por tipo
de arquivo e ano de publicação.

## 2. Iniciar o sistema

Execute no terminal:

```bash
python app.py
```

## 3. Listar documentos

Use a opção `1` do menu.

O sistema exibirá os arquivos agrupados por:

- Tipo: `pdf`, `epub`, `txt`, `md`, entre outros.
- Ano: ano de publicação informado no cadastro.

## 4. Adicionar documento existente

Use a opção `2`.

Campos solicitados:

1. Caminho do arquivo de origem.
2. Ano de publicação.
3. Novo nome, opcional.

O sistema copia o documento para a biblioteca. O arquivo original não é apagado.

## 5. Criar documento textual

Use a opção `3`.

Extensões permitidas para criação direta:

- `.txt`
- `.md`
- `.csv`
- `.json`

Para documentos como `.pdf` e `.epub`, recomenda-se usar a opção de adicionar
arquivo existente, pois esses formatos normalmente são gerados por outros
aplicativos.

## 6. Ler documento

Use a opção `4`.

Para arquivos textuais, o sistema mostra o conteúdo. Para arquivos binários,
como PDF ou ePUB, o sistema apresenta um resumo com nome, extensão e tamanho.

## 7. Abrir documento

Use a opção `5`.

O documento será aberto no aplicativo padrão do sistema operacional.

## 8. Renomear documento

Use a opção `6`.

Informe o caminho relativo atual e o novo nome. O sistema trata espaços,
acentos e caracteres especiais para evitar nomes problemáticos.

## 9. Remover documento

Use a opção `7`.

Por segurança, a remoção exige confirmação digitando `SIM`.

## 10. Criar, listar e remover diretórios

- Opção `8`: cria diretório.
- Opção `9`: lista diretórios.
- Opção `10`: remove diretório.

Na remoção de diretórios, o sistema pergunta se deve remover o conteúdo interno.
