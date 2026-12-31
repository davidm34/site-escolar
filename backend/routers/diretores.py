from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from models.usuarios import Diretores
from schemas.diretores import DiretorResponse, DiretorCreate, DiretorUpdate, DiretorDelete
from utils.geradorCredenciais import gerarCredenciais

router = APIRouter( 
    prefix="/diretores",
    tags="Diretores"
)


# Listar todos os diretores
@router.get("/", response_model=list[DiretorResponse])
def listar_diretores(db: Session = Depends(get_db)):
    diretores = db.query(Diretores).all()
    return diretores

# Criar um diretor
@router.post("/", response_model=DiretorResponse)
def criar_diretor(dados : DiretorCreate,  db : Session = Depends(get_db)):
    login, senha = gerarCredenciais(dados.nome_completo)
    novo_diretor = Diretores(
        nome_completo = dados.nome_completo,
        login = login,
        senha = senha,
    )
    db.add(novo_diretor)
    db.commit()
    db.refresh(novo_diretor)
    return novo_diretor

# Atualizar dados do diretor
@router.patch("/{diretor_id}", response_model=DiretorResponse)
def atualizar_diretor(dados: DiretorUpdate, db: Session = Depends(get_db)):
    diretor = db.query(Diretores).filter(Diretores.id == dados.id).first()

    if diretor is None:
        raise HTTPException(statuscode=401, detail="Diretor não encontrado")

    dados_atualizados = dados.model_dump(excluse_unset=True)
    for campo, valor in dados_atualizados.items():
        setattr(diretor, campo, valor)

    db.commit()
    db.refresh(diretor)
    return diretor

# Deletar Diretor 
@router.delete("/{diretor_id}", status_code=204)
def remover_diretor(dados: DiretorDelete, db: Session = Depends(get_db)):
    diretor = db.query(Diretores.filter(Diretores.id == dados.id).first())
    if diretor is None:
        raise HTTPException(status_code=401, detail="Diretor não encontrado")

    db.commit()
    db.delete(diretor)