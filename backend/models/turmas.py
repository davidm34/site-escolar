from sqlalchemy import Column, Integer, String, ForeignKey
from config.database import Base

class Turmas(Base):
    __tablename__ = "turmas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)


class Materias(Base):
    __tablename__ = "materias"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(255), nullable=False)


class MateriasDaTurma(Base):
    __tablename__ = "materias_da_turma"

    id = Column(Integer, primary_key=True, index=True)
    turma_id = Column(Integer, ForeignKey("turmas.id"), nullable=False)
    materia_id = Column(Integer, ForeignKey("materias.id"), nullable=False)


class AtribuicoesProfessores(Base):
    __tablename__ = "atribuicoes_professores"

    id = Column(Integer, primary_key=True, index=True)
    professor_id = Column(Integer, ForeignKey("professores.id"))
    materia_da_turma_id = Column(Integer, ForeignKey("materias_da_turma.id"))


class TurmasAvisos(Base):
    __tablename__ = "TurmasAvisos"

    aviso_id = Column(ForeignKey("avisos.id"), primary_key=True)
    turma_id = Column(ForeignKey("turma.id"), primary_key=True)
