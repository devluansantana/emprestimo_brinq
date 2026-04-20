from pydantic import BaseModel

class EmprestimoCreate(BaseModel):
    id: int
    crianca_id: int
    brinquedo_id: int
    data_emprestimo: str
    data_devolucao: str = None
    status: str = "ativo", "devolvido"
    multa: float = 0.0

class EmprestimoOutput(BaseModel):
    id: int
    crianca_id: int
    brinquedo_id: int
    data_emprestimo: str
    data_devolucao: str = None
    status: str = "ativo", "devolvido"
    multa: float = 0.0