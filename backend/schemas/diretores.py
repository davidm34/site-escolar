from pydantic import BaseModel

class DiretorCreate(BaseModel):
    nome_completo: str 

class DiretorUpdate(BaseModel):
    nome_completo: str
    