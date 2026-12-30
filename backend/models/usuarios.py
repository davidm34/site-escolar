from sqlalchemy import Column, Integer, String, ForeignKey
from config.database import Base


class Usuarios(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome_completo = Column(String(255), nullable=False)
    login = Column(String(100), nullable=False)
    senha = Column(String(100), nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "usuario"
    }


class Alunos(Usuarios):
    __tablename__ = "alunos"

    id = Column(Integer, ForeignKey("usuarios.id"), primary_key=True)
    turma_id = Column(Integer, ForeignKey("turmas.id"), nullable=False)

class Gestores(Usuarios):
    __tablename__ = "gestores"

    id = Column(Integer, ForeignKey("usuarios.id"), primary_key=True)

    __mapper_args__ = {
        "polymorphic_identity": "gestor"
    }


class Adminstradores(Gestores):
    __tablename__ = "adminstradores"

    id = Column(Integer, ForeignKey("gestores.id"), primary_key=True)


class Diretores(Gestores):
    __tablename__ = "diretores"

    id = Column(Integer, ForeignKey("gestores.id"), primary_key=True)

