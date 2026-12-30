from sqlalchemy import Column, Integer, ForeignKey, String, DateTime
from config.database import Base


class Avisos(Base):
    __tablename__ = "Avisos"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("gestores.id"))
    titulo = Column(String(255))
    conteudo = Column(String(255))
    publicado_em = Column(DateTime, nullable=False)
    