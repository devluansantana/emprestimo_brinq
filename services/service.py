from domain.crianca import CriancaCreate, Crianca
from repositories.memory import db
from schemas import Brinquedo

def cadastrar_brinquedo(brinquedo: Brinquedo) -> Brinquedo:
    db.brinquedo[brinquedo.id] = brinquedo
    return brinquedo
