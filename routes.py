from fastapi import APIRouter
from bson import ObjectId
from database import alunos_collection
from schemas import Aluno

router = APIRouter()

# GET - Listar todos os alunos
@router.get("/alunos")
def list_alunos():
    alunos = []

    for aluno in alunos_collection.find():
        aluno["_id"] = str(aluno["_id"])
        alunos.append(aluno)

    return alunos

# POST - Criar aluno
@router.post("/alunos")
def create_aluno(aluno: Aluno):
    aluno_dict = aluno.model_dump()
    result = alunos_collection.insert_one(aluno_dict)

    return {
        "message": "Aluno criado com sucesso",
        "id": str(result.inserted_id)
    }

# GET - Buscar aluno por ID
@router.get("/alunos/{aluno_id}")
def get_aluno(aluno_id: str):
    aluno = alunos_collection.find_one({"_id": ObjectId(aluno_id)})

    if aluno:
        aluno["_id"] = str(aluno["_id"])
        return aluno
    return {"error": "Aluno não encontrado"}

# PUT - Atualizar aluno
@router.put("/alunos/{aluno_id}")
def update_aluno(aluno_id: str, aluno: Aluno):
    aluno_dict = aluno.model_dump()
    result = alunos_collection.update_one(
        {"_id": ObjectId(aluno_id)},
        {"$set": aluno_dict}
    )
    if result.matched_count == 0:
        return {"error": "Aluno não encontrado"}
    return {"message": "Aluno atualizado com sucesso"}

# DELETE - Deletar aluno
@router.delete("/alunos/{aluno_id}")
def delete_aluno(aluno_id: str):
    result = alunos_collection.delete_one(
        {"_id": ObjectId(aluno_id)}
    )
    if result.deleted_count == 0:
        return {"error": "Aluno não encontrado"}
    return {"message": "Aluno deletado com sucesso"}