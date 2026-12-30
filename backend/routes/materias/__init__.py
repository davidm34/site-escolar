from fastapi import APIRouter
from pydantic import BaseModel, Field


app = APIRouter(prefix="/materias", tags=["Materias"])


class Status(BaseModel):
    code: str = Field(..., description="Código de status da operação")
    detail: str = Field(..., description="Mensagem de erro detalhada")


class Materia(BaseModel):
    id: int = Field(..., description="Identificador único da materia")
    titulo: str = Field(..., description="Título da materia")
    professores: list[str] = Field(..., description="Nomes dos professores responsáveis pela materia")
    horario: str = Field(..., description="Horário em que a materia é ministrada")


@app.get("/")
async def materias() -> list[Materia] | Status:
    """Retorna todas as materias disponíveis para o usuário.
    
    Estudante
    ---------
    Mostra todas as materias disponíveis para o estudante, 
    incluindo informações como título, professor e horário.

    Professor
    ---------
    Mostra todas as materias que o professor está ministrando,
    incluindo informações como título, lista de estudantes 
    e horários.

    Diretor
    -------
    Mostra todas as materias da instituição, incluindo informações como 
    título, professores associados, lista de estudantes e horários.
    """
    pass


@app.get("/{materia_id}")
async def materia(materia_id: int) -> Materia | Status:
    """Retorna informações detalhadas sobre uma materia específica.

    Estudante
    ---------
    Mostra informações detalhadas sobre a materia, incluindo título, professor e horários.

    Professor e Diretor
    -------------------
    Mostra informações detalhadas sobre a materia, incluindo título, lista de estudantes,
    professores associados e horários.

    """
    pass


class CriarMateria(BaseModel):
    titulo: str = Field(..., description="Título da nova materia")
    horario: str = Field(..., description="Horário em que a nova materia será ministrada")

@app.post("/")
async def cria_materia(payload: CriarMateria) -> Status:
    """Cria uma nova materia no sistema.

    Permite a usuários privilegiados criar uma nova materia, fornecendo informações como
    título, professor responsável e horários.

    Diretor e Administrador
    -----------------------
    Apenas diretores e administradores têm permissão para criar novas materias.
    """
    pass


class AtualizarMateria(BaseModel):
    titulo: str = Field(..., description="Título da nova materia")
    horario: str = Field(..., description="Horário em que a nova materia será ministrada")

@app.put("/{materia_id}")
async def atualiza_materia(materia_id: int, payload: AtualizarMateria) -> Status:
    """Atualiza informações de uma materia existente.
    
    Diretor e Administrador
    -----------------------
    Apenas diretores e administradores têm permissão para atualizar informações de materias existentes.
    """
    pass


@app.post("/{materia_id}/professores/{professor_id}")
async def adiciona_professor(materia_id: int, professor_id: int) -> Status:
    """Adiciona um professor a uma materia existente.
    
    Diretor e Administrador
    -----------------------
    Apenas diretores e administradores têm permissão para adicionar professores a materias.
    """
    pass

@app.delete("/{materia_id}/professores/{professor_id}")
async def remove_professor(materia_id: int, professor_id: int) -> Status:
    """Remove um professor de uma materia existente
    
    Diretor e Administrador
    -----------------------
    Apenas diretores e administradores têm permissão para remover professores de materias.
    """
    pass


@app.post("/{materia_id}/estudantes/{estudante_id}")
async def adiciona_estudante(materia_id: int, estudante_id: int) -> Status:
    """Adiciona um estudante a uma materia existente.

    Diretor e Administrador
    -----------------------
    Apenas diretores e administradores têm permissão para adicionar estudantes a materias.
    """
    pass


@app.delete("/{materia_id}/estudantes/{estudante_id}")
async def remove_estudante(materia_id: int, estudante_id: int) -> Status:
    """Remove um estudante de uma materia existente.
    
    Diretor e Administrador
    -----------------------
    Apenas diretores e administradores têm permissão para remover estudantes de materias.
    """
    pass


@app.delete("/{materia_id}")
async def remove_materia(materia_id: int) -> Status:
    """Remove uma materia do sistema.
    
    Diretor e Administrador
    -----------------------
    Apenas diretores e administradores têm permissão para remover materias do sistema.
    """
    pass
