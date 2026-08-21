# API de Livros

API REST desenvolvida em Python utilizando Flask para gerenciamento de livros.

## Sobre o projeto

Este projeto foi desenvolvido durante meus estudos de Python e Flask com o objetivo de praticar o desenvolvimento de APIs REST, manipulação de arquivos JSON, validação de dados e organização de código.

A API permite cadastrar, consultar, atualizar e remover livros, além de controlar o empréstimo e a devolução dos livros.

## Tecnologias

- Python
- Flask
- JSON

## Funcionalidades

- Listar todos os livros
- Buscar livro por ID
- Buscar livros por autor
- Cadastrar livro
- Atualizar livro
- Atualizar parcialmente um livro
- Remover livro
- Emprestar livro
- Devolver livro
- Validação de dados

## Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/API/livros` | Lista todos os livros |
| GET | `/API/livros/<id>` | Busca um livro pelo ID |
| GET | `/API/livros/autor/<autor>` | Busca livros por autor |
| POST | `/API/livros` | Cadastra um novo livro |
| PUT | `/API/livros/<id>` | Atualiza um livro |
| PATCH | `/API/livros/<id>` | Atualiza parcialmente um livro |
| DELETE | `/API/livros/<id>` | Remove um livro |
| POST | `/API/livros/<id>/emprestar` | Empresta um livro |
| POST | `/API/livros/<id>/devolver` | Devolve um livro |

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/Guilherme-Leme-Machado/api-livros-flask.git
cd api-livros-flask
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
```

### 3. Ative o ambiente virtual

No Windows:

```bash
.\venv\Scripts\Activate.ps1
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute a API

```bash
python api_livros.py
```

A API estará disponível em:

```text
http://127.0.0.1:5000
```

## Estrutura do projeto

```text
api-livros-flask/
├── .gitignore
├── README.md
├── requirements.txt
├── api_livros.py
├── abrir_arquivo.py
├── validar_livro.py
└── livros.json
```

## Objetivo

Este projeto faz parte do meu processo de aprendizado em Python e desenvolvimento de APIs REST com Flask.