from sqlalchemy.orm import BaseModel

class AlunoResponse(BaseModel):
    id: int
    nome_completo: str
    login: str
    senha: str
    cargo: str
    turma_id: int

class AlunosTurma(BaseModel):
    turma_id: str

class AlunoCreate(BaseModel):
    nome_completo: str
    turma_id: str

class AlunoUpdate(BaseModel):
    nome_completo: str
    senha: str
    turma_id: str

class AlunoDelete(BaseModel):
    id : int