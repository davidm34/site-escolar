from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from models.usuarios import Diretores
from schemas.diretores import DiretorResponse, DiretorCreate
from utils.geradorCredenciais import gerarCredenciais

router = APIRouter( 
    prefix="/diretores"
    tags="Diretores"
)


# Listar todos os diretores
@router.get("/", response_model=list[DiretorResponse])
def listar_diretores(db: Session = Depends(get_db)):
    diretores = db.query(Diretores).all()
    return diretores

@router.post("/", response_model=DiretorResponse)
def criar_diretor(dados : DiretorCreate,  db : Session = Depends(get_db)):
    login, senha = gerarCredenciais(dados.nome_completo)
    diretor = {
        'nome_completo' : dados.nome_completo,
        'login': login,
        'senha': senha,
        'cargo': 'diretor'
    }
    novo_diretor = Diretores(**diretor.model_dump())
    db.add(novo_diretor)
    db.commit()
    db.refresh(novo_diretor)
    return novo_diretor