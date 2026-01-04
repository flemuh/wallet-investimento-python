from application.servicos.busca_acao import busca_acao_dados
# from application.servicos.busca_cripto import busca_cripto_dados
from application.servicos.busca_cdi import busca_cdi_dados
from application.servicos.busca_selic import busca_selic_dados
from application.servicos.busca_ipca import busca_ipca_dados
from application.servicos.busca_etf import busca_etf_dados
from application.servicos.busca_bdr import busca_bdr_dados
from application.servicos.busca_fii import busca_fii_dados
from application import taxas
from application import tipos
from application import ativos

def busca_dados():
    urls = [
        # ('fundo', 'https://statusinvest.com.br/fundos-de-investimento/'),

        # Feitos
        # ('fii', 'https://statusinvest.com.br/fundos-imobiliarios/'),
        # ('etf', 'https://statusinvest.com.br/etfs/'),
        # ('bdr', 'https://statusinvest.com.br/bdrs/'),
        # ('acao', 'https://statusinvest.com.br/acoes/'),
        # ('cripto', 'https://api.binance.com/api/v3/klines?symbol='),
        ('cdi', 'https://www.b3.com.br/pt_br/'),
        ('selic', 'https://www.idinheiro.com.br/tabelas/tabela-selic/'),
        ('ipca', 'https://www.idinheiro.com.br/tabelas/tabela-ipca/'),

    ]

    for tipo, url in urls:
        try:
            if tipo == 'acao':
                dados = busca_acao_dados(url)
                salvar_campos_no_banco(dados, tipo)
            # if tipo == 'cripto':
            #     # dados = busca_cripto_dados(url)
            #     # salvar_campos_no_banco(dados, tipo)
            if tipo == 'cdi':
                dados = busca_cdi_dados(url)
                salvar_campos_no_banco(dados, tipo)
            if tipo == 'selic':
                dados = busca_selic_dados(url)
                salvar_campos_no_banco(dados, tipo)
            if tipo == 'ipca':
                dados = busca_ipca_dados(url)
                salvar_campos_no_banco(dados, tipo)
            if tipo == 'bdr':
                dados = busca_bdr_dados(url)
                salvar_campos_no_banco(dados, tipo)
            if tipo == 'etf':
                dados = busca_etf_dados(url)
                salvar_campos_no_banco(dados, tipo)
            if tipo == 'fii':
                dados = busca_fii_dados(url)
                salvar_campos_no_banco(dados, tipo)

        except ModuleNotFoundError as e:
            print(f'Módulo busca_{tipo} não encontrado.')
        except AttributeError as e:
            print(f'Função busca_{tipo} não encontrada no módulo.')


def buscar_id_tipo_por_descricao(descricao):
    # Buscar o ID do tipo com base na descrição
    tipo_id = tipos.find_one({'tipo_nome': descricao})
    return tipo_id['tipo_id'] if tipo_id else None


def salvar_campos_no_banco(dados, descricao):
    tipo_id = buscar_id_tipo_por_descricao(descricao)
    print('printando tipo')
    print(descricao)

    if tipo_id:
        # Inserir os registros no banco de dados
        for key, value in dados.items():
            new_dict = {chave: item for chave, item in value.items()}
            print('printando item')
            print(new_dict)
            new_dict['tipo'] = tipo_id

            ativos.insert_one(new_dict)
    else:
        print(f'Tipo não encontrado para descrição: {descricao}')