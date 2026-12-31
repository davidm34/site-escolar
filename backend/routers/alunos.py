from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from models.usuarios import Alunos
from models.turmas import Turmas
from schemas.alunos import AlunoResponse, AlunosTurma, AlunoCreate, AlunoUpdate, AlunoDelete
from utils.geradorCredenciais import gerarCredenciais

router = APIRouter(
    prefix = "/alunos",
    tags = "Alunos"
)

@router.get("/", response_model=list[AlunoResponse])
def listar_alunos_turma(dados: AlunosTurma, db : Session = Depends(get_db)):
    id_turma = db.query(Turmas).filter(Turmas.id == dados.turma_id).first()
    if id_turma is None: 
        raise HTTPException(status_code=401, detail="Turma não encontrada")
    
    alunos = db.query(Alunos).filter(Alunos.turma_id == dados.turma_id).all()
    if alunos is None:
        raise HTTPException(status_code=401, detail="A turma não possui nenhum aluno")
    return alunos

@router.patch("/", response_model=AlunoResponse)
def criar_aluno(dados: AlunoCreate, db : Session = Depends(get_db)):
    id_turma = db.query(Turmas).filter(Turmas.id == dados.turma_id).first()
    if id_turma is None: 
        raise HTTPException(status_code=401, detail="Turma não encontrada")
    