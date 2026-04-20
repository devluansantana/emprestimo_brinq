from dataclasses import dataclass

@dataclass(frozen=True)
class Emprestimo:
    id: int
    crianca_id: int
    brinquedo_id: int
    data_emprestimo: str
    data_devolucao: str = None
    status: str = "ativo" , "devolvido" 
    multa: float = 0.0