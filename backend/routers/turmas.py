from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.db import get_db
from models.turmas import Turmas
from schemas.turmas import TurmasResponse, TurmaCreate, TurmaUpdate, TurmaDelete


router = APIRouter(
    prefix = "/turmas",
    tags = "Turmas"
)


@router.get("/", response_model=list[TurmasResponse])
def listar_turmas(db : Session = Depends(get_db)):
    turmas = db.query(Turmas).all()
    return turmas

@router.patch("/", response_model=TurmasResponse)
def criar_turma(dados: TurmaCreate, db : Session = Depends(get_db)):
    turma_existe = db.query(Turmas).filter(Turmas.nome == dados.nome).first()
    if turma_existe is not None: 
        raise HTTPException(status_code=409, detail="Turma já existente")

    db.add(dados)
    db.commit()
    db.refresh(dados)
    return dados

    