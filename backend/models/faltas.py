from sqlalchemy import Column, ForeignKey, Date, DateTime
from config.database import Base


class Faltas(Base):
    __tablename__ = "faltas"

    data = Column(Date, primary_key=True)
    aluno_id = Column(ForeignKey("alunos.id"), primary_key=True)
    atribuicao_professor_id = Column(ForeignKey("atribuicoes_professores.id"), primary_key=True)
    alterado_por_id = Column(ForeignKey("gestores.id"))
    alterado_em = Column(DateTime, nullable=False)