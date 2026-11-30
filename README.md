# Sistema de Gerenciamento de Produtos

## 1. Descrição do projeto

Este projeto consiste em um sistema web para gerenciamento de produtos, permitindo cadastrar, visualizar, editar, pesquisar e excluir produtos.

O sistema também permite associar produtos a categorias, definir preços e adicionar imagens.

### Tecnologias utilizadas

- **Python:** linguagem de programação utilizada no desenvolvimento.
- **Flask:** framework utilizado para desenvolver a aplicação web.
- **Flask-SQLAlchemy:** integração entre Flask e SQLAlchemy para gerenciamento do banco de dados.
- **SQLite:** banco de dados utilizado para armazenar as informações.
- **HTML:** estruturação das páginas.
- **CSS:** estilização da interface.
- **Jinja2:** mecanismo de templates utilizado pelo Flask.

## 2. Como executar o projeto localmente

### Pré-requisitos

- Python 3.13 ou superior.
- Git.
- [uv](https://docs.astral.sh/uv/) para gerenciamento das dependências.

### Passo a passo

**1. Clone o repositório:**

```bash
git clone URL_DO_REPOSITORIO
```

**2. Entre na pasta do projeto:**

```bash
cd NOME_DO_PROJETO
```

**3. Instale as dependências:**

```bash
uv sync
```

**4. Execute a aplicação:**

```bash
uv run python app.py
```

**5. Acesse o sistema:**

Abra o navegador e acesse:

```text
http://127.0.0.1:5000
```

## 3. Comandos Git utilizados

Abaixo estão os principais comandos utilizados para inicializar o repositório, adicionar arquivos, realizar commits e enviar o projeto ao GitHub.

### Inicialização do repositório

```bash
git init
```

Inicializa um novo repositório Git na pasta do projeto.

### Verificação dos arquivos

```bash
git status
```

Mostra os arquivos modificados, adicionados ou ainda não rastreados pelo Git.

### Adicionar arquivos

```bash
git add .
```

Adiciona todos os arquivos não ignorados pelo `.gitignore` à área de preparação (*staging area*).

### Criar um commit

```bash
git commit -m "Primeiro commit"
```

Registra as alterações adicionadas, utilizando uma mensagem que descreve o conteúdo do commit.

### Definir a branch principal

```bash
git branch -M main
```

Define o nome da branch principal como `main`.

### Conectar ao GitHub

```bash
git remote add origin URL_DO_REPOSITORIO
```

Adiciona o repositório remoto do GitHub, permitindo enviar e receber alterações.

### Enviar o projeto ao GitHub

```bash
git push -u origin main
```

Envia os commits locais para a branch `main` do repositório remoto. A opção `-u` configura o acompanhamento da branch remota para os próximos envios.

### Enviar atualizações futuras

```bash
git add .
git commit -m "Descrição das alterações"
git push
```

Adiciona as alterações, cria um novo commit e envia as atualizações ao GitHub.
