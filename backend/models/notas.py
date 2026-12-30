from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime
from config.database import Base


class Unidades(Base):
    __tablename__ = "Unidade"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)


class Notas(Base):
    __tablename__ = "notas"

    id = Column(Integer, primary_key=True, index=True)
    aluno_id = Column(Integer, ForeignKey("alunos.id"), nullable=False)
    materias_turma_id = Column(Integer, ForeignKey("materias_da_turma.id"))
    atribuicao_professor_id = Column(Integer, ForeignKey("atribuicoes_professores.id"))
    unidade_letiva_id = Column(Integer, ForeignKey("unidades.id"))
    alterado_por_id = Column(Integer, ForeignKey("gestores.id"))
    valor = Column(Float, nullable=True)
    alterado_em = Column(DateTime, nullable=True)
