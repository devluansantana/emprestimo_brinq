from domain import Brinquedo
from repositories.memory import db

def cadastrar_brinquedo(brinquedo: Brinquedo) -> Brinquedo:
    novo_id = len(db.brinquedos) + 1
    novo_brinquedo = Brinquedo(id=novo_id, nome=brinquedo.nome, faixa_etaria=brinquedo.faixa_etaria, disponibilidade=brinquedo.disponibilidade)
    db.brinquedos[novo_id] = novo_brinquedo
    return novo_brinquedo