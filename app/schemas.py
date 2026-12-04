from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class TarefaCreate(BaseModel):
    titulo: str = Field(min_length=1, max_length=120)
    descricao: str | None = Field(default=None, max_length=500)
    concluida: bool = False


class TarefaUpdate(BaseModel):
    titulo: str | None = Field(default=None, min_length=1, max_length=120)
    descricao: str | None = Field(default=None, max_length=500)
    concluida: bool | None = None


class TarefaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descricao: str | None
    concluida: bool
    criada_em: datetime
