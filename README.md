# API de Tarefas (FastAPI)

Uma API simples que fiz para praticar CRUD com FastAPI. A ideia é gerenciar tarefas do dia a dia (criar, listar, atualizar e remover), salvando tudo em SQLite.

## O que usei
- Python + FastAPI
- SQLAlchemy (SQLite)
- Pydantic para validar os dados
- Pytest + HTTPX nos testes
- Docker

## Rotas
- `GET /health` — status da API
- `POST /tarefas` — cria tarefa
- `GET /tarefas` — lista tarefas (aceita `?concluida=true/false`)
- `GET /tarefas/{id}` — busca por id
- `PUT /tarefas/{id}` — atualiza
- `DELETE /tarefas/{id}` — remove

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Depois dá pra abrir a doc em `http://localhost:8000/docs`.

## Testes
```bash
pytest -q
```

## Docker
```bash
docker build -t api-tarefas .
docker run -p 8000:8000 api-tarefas
```
