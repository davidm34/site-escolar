from pydantic import BaseModel

class DiretorResponse(BaseModel):
    id: int
    nome_completo: str
    login: str
    senha: str
    cargo: str

class DiretorCreate(BaseModel):
    nome_completo: str

class DiretorUpdate(BaseModel):
    nome_completo: str
    senha: str

class DiretorDelete(BaseModel):
    id : int