# Escola API - CRUD com FastAPI e MongoDB 🏫

Uma aplicação backend para gerenciar os dados de alunos matriculados em uma escola. Criada utilizando **FastAPI**, **MongoDB** como banco NoSQL e **Docker** para contêinerizar a aplicação e facilitar a execução.

Este projeto adota uma arquitetura modular, separando responsabilidades.

## 📦 Tecnologias
- [Python 3.10](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/) (Web Framework rápido)
- [MongoDB](https://www.mongodb.com/) (Banco de Dados NoSQL)
- [PyMongo](https://pymongo.readthedocs.io/) 
- [Docker](https://www.docker.com/) & Docker Compose

## 🗂️ Arquitetura do Projeto
A estrutura do projeto está organizada de forma modular:

```bash
.
├── docker-compose.yaml     # Configuração do Docker Compose
├── Dockerfile              # Imagem Docker
├── requirements.txt        
└── app/                    # Código fonte da aplicação
    ├── main.py             # Arquivo inicial, cria a instância do FastAPI
    ├── database.py         # Conexão principal com o MongoDB
    ├── routes.py           # Endpoints do CRUD
    └── schemas.py          # Modelos do pydantic (Validação)
```

## 🎒 Schema — Entidade Aluno
Cada `Aluno` inserido no sistema contém os seguintes atributos exigidos:
- **`nome`** (str) - Nome completo
- **`matricula`** (str) - Número de registro do aluno
- **`idade`** (int) - Idade do aluno
- **`nome_responsavel`** (str) - Nome do pai/mãe ou responsável legal

---

## 🚀 Como Executar o Projeto

Certifique-se de ter o Docker e o Docker Compose instalados.

1. **Suba os containers da aplicação e banco de dados:**
```bash
docker compose up --build -d
```

2. **Verifique os logs (opcional):**
```bash
docker compose logs api
```

## 🧪 Testando as Rotas do CRUD

Para interface visual, acesse:
[http://localhost:8000/docs](http://localhost:8000/docs)

- `GET /alunos` - Para listar todos
- `POST /alunos` - Para salvar
- `GET /alunos/{id}` - Para buscar os detalhes
- `PUT /alunos/{id}` - Para atualizar os dados
- `DELETE /alunos/{id}` - Para remover
