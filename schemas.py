from pydantic import BaseModel

class Aluno(BaseModel):
    nome: str
    matricula: str
    idade: int
    nome_responsavel: str