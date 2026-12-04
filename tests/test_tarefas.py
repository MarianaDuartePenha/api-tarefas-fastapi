import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


@pytest.fixture()
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_crud_tarefa(client):
    # criar
    r = client.post("/tarefas", json={"titulo": "Estudar FastAPI", "descricao": "CRUD"})
    assert r.status_code == 201
    tarefa = r.json()
    assert tarefa["titulo"] == "Estudar FastAPI"
    assert tarefa["concluida"] is False
    tid = tarefa["id"]

    # listar
    r = client.get("/tarefas")
    assert r.status_code == 200
    assert len(r.json()) == 1

    # buscar
    r = client.get(f"/tarefas/{tid}")
    assert r.status_code == 200

    # atualizar
    r = client.put(f"/tarefas/{tid}", json={"concluida": True})
    assert r.status_code == 200
    assert r.json()["concluida"] is True

    # filtrar
    r = client.get("/tarefas", params={"concluida": True})
    assert len(r.json()) == 1

    # remover
    r = client.delete(f"/tarefas/{tid}")
    assert r.status_code == 204

    r = client.get(f"/tarefas/{tid}")
    assert r.status_code == 404
