from sqlalchemy.orm import BaseModel

class TurmasResponse(BaseModel):
    id: int
    nome: str

class TurmaCreate(BaseModel):
    nome: str

class TurmaUpdate(BaseModel):
    nome: str

class TurmaDelete(BaseModel):
    id: int 