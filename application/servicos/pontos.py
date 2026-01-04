# Serve para saber se ativo esta apto a compra ou a venda
from datetime import datetime


# mudar implementação para chamar arquivos ANALISE e colocar codigo de cada tipo la
def calcular_pontos(ativo, tipo):
    def add_ponto_compra(ponto=1):
        ativo['ativo_pontos_compra'] += ponto

    def add_ponto_venda(ponto=1):
        ativo['ativo_pontos_venda'] += ponto

    if tipo == "acao":

        tempo_meses = (datetime.now() - datetime.strptime(ativo["ativo_data_com"], "%d/%m/%Y")).days / 30
        if tempo_meses < 12:
            add_ponto_venda()

        if tempo_meses > 16:
            add_ponto_compra()

        if tempo_meses > 24:
            add_ponto_compra()

        if tempo_meses > 36:
            add_ponto_compra()

        if tempo_meses > 36:
            add_ponto_compra()

        if ativo["ativo_volume"] > 5311964.0:
            add_ponto_compra()
        if ativo["ativo_valorizacao_12meses"] > 0.15:
            add_ponto_compra()
        if ativo["ativo_dividendo_yield"] > 0.018:
            add_ponto_compra()
        if ativo["ativo_tag_along"] > 0.65:
            add_ponto_compra()
        if ativo["ativo_liquidez_media_diaria"] > 15089824:
            add_ponto_compra()
        if ativo["ativo_numero_contratos"] > 200:
            add_ponto_compra()
        if ativo["ativo_participacao_ibov"] > 0.05:
            add_ponto_compra()
        if ativo["ativo_tomador"] > 0.05:
            add_ponto_compra()
        if ativo["ativo_doador"] > 0.05:
            add_ponto_compra()
        if ativo["ativo_numero_acoes_alugadas"] > 1006948:
            add_ponto_compra()

    if tipo == "fundo":
        if ativo["'ativo_taxa_adm'"] < 0.35:
            add_ponto_compra()
        if ativo['ativo_rentabilidade_12m'] > 12:
            add_ponto_compra()
        if ativo["Rentabilidade 12M"] > 14:
            add_ponto_compra()
        if ativo["Patrimônio Líquido"] > 2000000:
            add_ponto_compra()
        if ativo["Patrimônio Líquido"] > 5000000:
            add_ponto_compra()
        if ativo["Patrimônio Líquido"] > 10000000:
            add_ponto_compra()
        if ativo["Patrimônio Líquido"] > 20000000:
            add_ponto_compra()
        if ativo["Patrimônio Líquido"] > 1000000000:
            add_ponto_compra()
        if ativo["PL Médio 12M"] > 6:
            add_ponto_compra()
        if ativo["Volatilidade 12M"] < 2:
            add_ponto_compra()
        if ativo["Volatilidade 12M"] > 50:
            add_ponto_compra()

    if tipo == "fii":
        if ativo["ativo_taxa_administracao"] > 0.098:
            add_ponto_venda()

        if ativo["ativo_valorizacao_12meses"] > 0.005:
            add_ponto_compra()

        if ativo["ativo_dividendo_yield"] > 0.11:
            add_ponto_compra()

        if ativo["ativo_dividendo_yield"] > 0.11:
            add_ponto_compra()

        if ativo["ativo_liquidez_media_diaria"] > 400486.43:
            add_ponto_compra()

    if tipo == "bdr":
        if ativo["ativo_volume"] > 1563890.0:
            add_ponto_compra()
            add_ponto_compra()

        if ativo["ativo_numero_etfs_alugadas"] > 18.000:
            add_ponto_compra()
            add_ponto_compra()

        if ativo["ativo_liquidez_media_diaria"] > 100220.0:
            add_ponto_compra()
            add_ponto_compra()

        if ativo['ativo_valorizacao_12meses'] > 0.6:
            add_ponto_compra()
            add_ponto_compra()
            add_ponto_compra()

        if ativo['ativo_dividendo_yield'] > 0.6:
            add_ponto_compra()
            add_ponto_compra()
            add_ponto_compra()

        if ativo["ativo_tomador"] > 5:
            add_ponto_compra()

        if ativo["ativo_doador"] > 5:
            add_ponto_compra()

    if tipo == "etf":
        if ativo["ativo_volume"] > 1563890.0:
            add_ponto_compra()
            add_ponto_compra()

        if ativo["ativo_numero_etfs_alugadas"] > 18.000:
            add_ponto_compra()
            add_ponto_compra()

        if ativo['ativo_liquidez_media_diaria'] > 1000000:
            add_ponto_compra()
            add_ponto_compra()

        if ativo['ativo_valorizacao_12meses'] > 0.6:
            add_ponto_compra()
            add_ponto_compra()
            add_ponto_compra()

        if ativo["ativo_tomador"] > 5:
            add_ponto_compra()

        if ativo["ativo_doador"] > 5:
            add_ponto_compra()

    return ativo
