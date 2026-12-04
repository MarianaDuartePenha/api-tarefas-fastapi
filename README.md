# API de Tarefas (FastAPI)

Projeto 1/5 do portfólio de APIs REST em Python — nível **simples**.

API REST para gerenciamento de tarefas (CRUD), com validação de dados, persistência em SQLite e testes automatizados.

## Stack
- Python 3.12 + FastAPI
- SQLAlchemy + SQLite
- Pydantic v2
- Pytest + HTTPX
- Docker

## Endpoints
| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | Status da API |
| POST | `/tarefas` | Cria uma tarefa |
| GET | `/tarefas` | Lista tarefas (filtro `?concluida=true/false`) |
| GET | `/tarefas/{id}` | Busca tarefa por ID |
| PUT | `/tarefas/{id}` | Atualiza tarefa |
| DELETE | `/tarefas/{id}` | Remove tarefa |

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Documentação interativa: http://localhost:8000/docs

## Testes
```bash
pytest -q
```

## Docker
```bash
docker build -t api-tarefas .
docker run -p 8000:8000 api-tarefas
```

## Estrutura
```text
app/
  main.py       # app FastAPI
  database.py   # engine/sessão SQLAlchemy
  models.py     # modelo ORM
  schemas.py    # schemas Pydantic
  routers.py    # rotas CRUD
tests/
  test_tarefas.py
```
