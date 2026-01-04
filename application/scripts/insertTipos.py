from application.models.tipo import Tipo
from application import tipos


def inserir_tipos():
    tipos_inseridos = [
        Tipo(tipo_id=1, tipo_nome="cdbpre", tipo_nome_desc="CBD Prefixado"),
        Tipo(tipo_id=2, tipo_nome="cdbcdi", tipo_nome_desc="CBD CDI"),
        Tipo(tipo_id=3, tipo_nome="cbdipca", tipo_nome_desc="CBD Ipca"),
        Tipo(tipo_id=4, tipo_nome="cbdselic", tipo_nome_desc="CBD Selic"),
        Tipo(tipo_id=5, tipo_nome="lcipre", tipo_nome_desc="LCI Prefixado"),
        Tipo(tipo_id=6, tipo_nome="lcipca", tipo_nome_desc="LCI IPCA"),
        Tipo(tipo_id=7, tipo_nome="lcicdi", tipo_nome_desc="LCI CDI"),
        Tipo(tipo_id=8, tipo_nome="lcaipca", tipo_nome_desc="LCA IPCA"),
        Tipo(tipo_id=9, tipo_nome="lcapre", tipo_nome_desc="LCA Prefixado"),
        Tipo(tipo_id=10, tipo_nome="lcaselic", tipo_nome_desc="LCA Selic"),
        Tipo(tipo_id=11, tipo_nome="lcacdi", tipo_nome_desc="LCA CDI"),
        Tipo(tipo_id=12, tipo_nome="lc", tipo_nome_desc="LC"),
        Tipo(tipo_id=13, tipo_nome="tesouroipca", tipo_nome_desc="Tesouro Ipca"),
        Tipo(tipo_id=14, tipo_nome="tesouroselic", tipo_nome_desc="Tesouro Selic"),
        Tipo(tipo_id=15, tipo_nome="tesouropre", tipo_nome_desc="Tesouro Prefixado"),
        Tipo(tipo_id=16, tipo_nome="fundo", tipo_nome_desc="Fundo"),
        Tipo(tipo_id=17, tipo_nome="acao", tipo_nome_desc="Ação"),
        Tipo(tipo_id=18, tipo_nome="fii", tipo_nome_desc="Fii"),
        Tipo(tipo_id=19, tipo_nome="etf", tipo_nome_desc="Etf"),
        Tipo(tipo_id=20, tipo_nome="cripto", tipo_nome_desc="cripto"),
        Tipo(tipo_id=22, tipo_nome="usd", tipo_nome_desc="USD"),
        Tipo(tipo_id=23, tipo_nome="ipca", tipo_nome_desc="IPCA"),
        Tipo(tipo_id=24, tipo_nome="selic", tipo_nome_desc="SELIC")
    ]

    # Inserir os tipos na coleção
    for tipo in tipos_inseridos:
        tipos.insert_one(tipo.to_dict())
