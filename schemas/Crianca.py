from pydantic import BaseModel

class CriancaCreate(BaseModel):
    id: int
    nome: str
    idade: int
    responsavel: str

class CriancaOutput(BaseModel):
    id: int
    nome: str
    idade: int
    responsavel: str