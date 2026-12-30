from sqlalchemy import Column, Integer, String, ForeignKey
from config.database import Base

class Turmas(Base):
    __tablename__ = "turmas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)


class Materias(Base):
    __table