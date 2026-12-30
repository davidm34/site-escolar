from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db
from models.diretor import DiretorModel

router = APIRouter( 
    prefix="/diretores"
    tags="Diretores"
)


@router.get("/", response_model=)