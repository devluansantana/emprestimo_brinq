from schema.Crianca import CriancaCreate
from domain.crianca import Crianca
from repositories.memory import db

def cadastrar_crianca(crianca: CriancaCreate) -> Crianca:
    novo_id = len(db.criancas) + 1
    nova_crianca = Crianca(id=novo_id, nome=crianca.nome, idade=crianca.idade, responsavel=crianca.responsavel)
    db.criancas[novo_id] = nova_crianca
    return nova_crianca