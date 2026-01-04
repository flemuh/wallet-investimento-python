from application import db
from application.scripts import insertTipos, insertTaxas
from application.servicos import busca_dados


def limpa_tudo_roda_script():
    print("drop tipos")
    db.drop_collection('tipos')
    print("drop ativos")
    db.drop_collection('ativos')
    print("drop taxas")
    db.drop_collection('taxas')
    print("Banco Limpo")

    print("inserindo tipo")
    insertTipos.inserir_tipos()
    print("inserindo ativos")
    insertAtivos.inserir_ativos()
    print("inserindo taxas")
    insertTaxas.inserir_taxas()
    print("Scripts Rodados")

def limpa_ativos_roda_todos_busca():
    db.drop_collection('ativos')
    print("Ativos Limpos")
    busca_dados.busca_dados()
    print("Ativos gravados")

def meu_cron_job():
    print('Iniciando cron')
    limpa_tudo_roda_script()
    limpa_ativos_roda_todos_busca()

# meu_cron_job()
