from application import ativos


def inserir_ativos():
    ativos.create_index([("ativo_nome", 1)])
