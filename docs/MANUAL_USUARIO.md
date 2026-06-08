# Manual do Usuário

## 1. Finalidade do sistema

O Sistema de Gerenciamento de Biblioteca Digital foi desenvolvido para apoiar a organização de documentos digitais em uma biblioteca universitária.

A aplicação cria uma estrutura padronizada por tipo de arquivo e ano de publicação, facilitando a localização de artigos, teses, livros, relatórios e outros materiais acadêmicos.

## 2. Iniciar o sistema

Execute o comando abaixo no terminal, dentro da pasta do projeto:

```bash
python app.py
```

Após a execução, o menu principal será exibido no terminal.

## 3. Listar documentos

Use a opção `1` do menu.

O sistema exibirá os documentos agrupados por:

- tipo de arquivo, como `pdf`, `epub`, `txt` ou `md`;
- ano de publicação informado no cadastro.

## 4. Adicionar documento existente

Use a opção `2`.

O sistema solicitará:

1. caminho do arquivo de origem;
2. ano de publicação;
3. novo nome, caso o usuário queira renomear o arquivo ao cadastrá-lo.

O documento é copiado para a pasta `biblioteca/`. O arquivo original não é apagado.

## 5. Criar documento textual

Use a opção `3`.

Extensões permitidas para criação direta:

- `.txt`
- `.md`
- `.csv`
- `.json`

Para documentos como `.pdf` e `.epub`, o caminho correto é usar a opção de adicionar documento existente, pois esses formatos normalmente são gerados por outros aplicativos.

## 6. Ler documento

Use a opção `4`.

Para arquivos textuais, o conteúdo é exibido no terminal. Para arquivos binários, como PDF ou ePUB, o sistema mostra um resumo com nome, extensão e tamanho aproximado.

## 7. Abrir documento

Use a opção `5`.

O documento será aberto no aplicativo padrão do sistema operacional.

## 8. Renomear documento

Use a opção `6`.

Informe o caminho relativo atual e o novo nome. O sistema normaliza o nome informado, removendo acentos, espaços e caracteres que poderiam dificultar a manipulação do arquivo.

## 9. Remover documento

Use a opção `7`.

Por segurança, a remoção exige confirmação digitando `SIM`.

## 10. Criar, listar e remover diretórios

As opções relacionadas a diretórios são:

- opção `8`: criar diretório;
- opção `9`: listar diretórios;
- opção `10`: remover diretório.

Na remoção de diretórios, o sistema pergunta se o conteúdo interno também deve ser removido.
