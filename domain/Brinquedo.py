from dataclasses import dataclass

@dataclass(frozen=True)
class Brinquedo:
    id: int
    nome: str
    categoria: str
    faixa_etaria_min: int
    disponivel: bool =True