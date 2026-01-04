from application.models.taxa import Taxa
from application import taxas


def inserir_taxas():
    taxas.create_index([("taxa_nome", 1)])
    taxas.create_index([("taxa_id", 1)])

    taxas_inseridas = [
        Taxa(taxa_id=1, taxa_nome="b3", taxa_valor=0, taxa_procentagem=0.02),
        Taxa(taxa_id=2, taxa_nome="binance", taxa_valor=0, taxa_procentagem=0.01),
        Taxa(taxa_id=3, taxa_nome="selic", taxa_valor=0, taxa_procentagem=0),
        Taxa(taxa_id=4, taxa_nome="ipca", taxa_valor=0, taxa_procentagem=0),
        Taxa(taxa_id=5, taxa_nome="cdi", taxa_valor=0, taxa_procentagem=0),
        Taxa(taxa_id=6, taxa_nome="binance_saque", taxa_valor=3.5, taxa_procentagem=0),
    ]

    # Inserir as taxas na coleção
    for taxa in taxas_inseridas:
        taxas.insert_one(taxa.to_dict())
