from fastapi import APIRouter


app = APIRouter(prefix="/materias", tags=["Materias"])


@app.get("/")
async def materias():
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
    return {"message": "List of materias"}

@app.post("/")
async def cria_materia():
    """Cria uma nova materia no sistema.

    Permite a usuários privilegiados criar uma nova materia, fornecendo informações como
    título, professor responsável e horários.

    Atenção
    -------
    Apenas diretores e administradores têm permissão para criar novas materias.
    """
    return {"message": "Create a new materias"}

@app.get("/{materia_id}")
async def materia(materia_id: int):
    """Retorna informações detalhadas sobre uma materia específica.

    Estudante
    ---------
    Mostra informações detalhadas sobre a materia, incluindo título, professor e horários.

    Professor e Diretor
    -------------------
    Mostra informações detalhadas sobre a materia, incluindo título, lista de estudantes,
    professores associados e horários.

    """
    return {"message": f"Get materias with ID {materia_id}"}

@app.delete("/{materia_id}")
async def remove_materia(materia_id: int):
    """Remove uma materia do sistema.
    
    Atenção
    -------
    Apenas diretores e administradores têm permissão para remover materias do sistema.
    """
    return {"message": f"Delete materias with ID {materia_id}"}
