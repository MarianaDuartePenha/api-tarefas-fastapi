from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .database import get_db
from .models import Tarefa
from .schemas import TarefaCreate, TarefaUpdate, TarefaOut

router = APIRouter(prefix="/tarefas", tags=["tarefas"])


@router.post("", response_model=TarefaOut, status_code=201)
def criar_tarefa(payload: TarefaCreate, db: Session = Depends(get_db)):
    tarefa = Tarefa(**payload.model_dump())
    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)
    return tarefa


@router.get("", response_model=list[TarefaOut])
def listar_tarefas(
    concluida: bool | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Tarefa)
    if concluida is not None:
        query = query.filter(Tarefa.concluida == concluida)
    return query.order_by(Tarefa.id.desc()).all()


@router.get("/{tarefa_id}", response_model=TarefaOut)
def buscar_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa = db.get(Tarefa, tarefa_id)
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


@router.put("/{tarefa_id}", response_model=TarefaOut)
def atualizar_tarefa(tarefa_id: int, payload: TarefaUpdate, db: Session = Depends(get_db)):
    tarefa = db.get(Tarefa, tarefa_id)
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    for campo, valor in payload.model_dump(exclude_unset=True).items():
        setattr(tarefa, campo, valor)
    db.commit()
    db.refresh(tarefa)
    return tarefa


@router.delete("/{tarefa_id}", status_code=204)
def remover_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa = db.get(Tarefa, tarefa_id)
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    db.delete(tarefa)
    db.commit()
