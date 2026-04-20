from pydantic import BaseModel

class BrinquedoCreate(BaseModel):
    id: int
    nome: str
    categoria: str
    faixa_etaria: int
    disponivel: bool = True

class BrinquedoOutput(BaseModel):
    id: int
    nome: str
    categoria: str
    faixa_etaria: int
    disponivel: bool