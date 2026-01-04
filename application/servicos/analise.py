from application.analises import acao, cripto
from application.analises import etf
from application.analises import fii
from application.analises import fundos

def calcular_analise(titulo, ativo, valor, taxa_contratada, meses):
    if titulo == 'cdbpre':
        return prefixado(valor, taxa_contratada, meses)
    elif titulo == 'cdbcdi':
        return cdi(valor, taxa_contratada, meses, ativo['taxacdi'])
    elif titulo == 'cbdipca':
        return ipca(valor, taxa_contratada, meses, ativo['taxaipca'])
    elif titulo == 'cbdselic':
        return selic(valor, taxa_contratada, meses, ativo['taxa_selic'])
    elif titulo == 'lcipre':
        return prefixado(valor, taxa_contratada, meses, imposto=False)
    elif titulo == 'lcicdi':
        return cdi(valor, taxa_contratada, meses, ativo['taxacdi'], imposto=False)
    elif titulo == 'lcaipca':
        return ipca(valor, taxa_contratada, meses, ativo['taxaipca'], imposto=False)
    elif titulo == 'lcaicdi':
        return cdi(valor, taxa_contratada, meses, ativo['taxacdi'], imposto=False)
    elif titulo == 'lc':
        return cdi(valor, taxa_contratada, meses, ativo['taxacdi'])
    elif titulo == 'tesouroipca':
        return ipca(valor, taxa_contratada, meses, ativo['taxaipca'])
    elif titulo == 'tesouroselic':
        return selic(valor, taxa_contratada, meses, ativo['taxa_selic'])
    elif titulo == 'tesouropre':
        return prefixado(valor, taxa_contratada, meses)
    elif titulo == 'fundo' :
        return prefixado(valor, taxa_contratada, meses)
    elif titulo == 'acao':
        return acao.analisa_acao(ativo, titulo, valor, meses, ativo['pontos'])
    elif titulo == 'fii':
        return fii.analisa_fii(ativo, titulo, valor, meses, ativo['pontos'])
    elif titulo == 'etf':
        return etf.analisa_etf(ativo, titulo, valor, meses, ativo['pontos'])
    elif titulo == 'cripto':
        return cripto.analisa_cripto(ativo, titulo, valor, meses)
    return {}


def cdi(valor, taxa_contratada, meses, taxacdi, imposto=True):
    procentagem = taxa_contratada
    valor_total = valor * (1 + (taxacdi / 100 * meses))
    lucro_projecao = valor_total - valor

    if imposto:
        imposto_percentual = 0
        if meses < 6:
            imposto_percentual = 22.5
        elif meses < 12:
            imposto_percentual = 20.0
        elif meses < 24:
            imposto_percentual = 17.5
        else:
            imposto_percentual = 15.0

        imposto_valor = lucro_projecao * (imposto_percentual / 100)
        lucro_projecao -= imposto_valor
        valor_total -= imposto_valor

    return {
        'procentagem': procentagem,
        'valor': valor,
        'valorTotal': valor_total,
        'lucroProjecao': lucro_projecao
    }

def ipca(valor, taxa_contratada, meses, taxaipca, imposto=True):
    procentagem = taxa_contratada
    valor_total = valor * (1 + (taxaipca / 100 * meses))
    lucro_projecao = valor_total - valor

    if imposto:
        imposto_percentual = 0
        if meses < 6:
            imposto_percentual = 22.5
        elif meses < 12:
            imposto_percentual = 20.0
        elif meses < 24:
            imposto_percentual = 17.5
        else:
            imposto_percentual = 15.0

        imposto_valor = lucro_projecao * (imposto_percentual / 100)
        lucro_projecao -= imposto_valor
        valor_total -= imposto_valor

    return {
        'procentagem': procentagem,
        'valor': valor,
        'valorTotal': valor_total,
        'lucroProjecao': lucro_projecao
    }

def selic(valor, taxa_contratada, meses, taxa_selic, imposto=True):
    procentagem = taxa_contratada
    valor_total = valor * (1 + (taxa_selic / 100 * meses))
    lucro_projecao = valor_total - valor

    if imposto:
        imposto_percentual = 0
        if meses < 6:
            imposto_percentual = 22.5
        elif meses < 12:
            imposto_percentual = 20.0
        elif meses < 24:
            imposto_percentual = 17.5
        else:
            imposto_percentual = 15.0

        imposto_valor = lucro_projecao * (imposto_percentual / 100)
        lucro_projecao -= imposto_valor
        valor_total -= imposto_valor

    return {
        'procentagem': procentagem,
        'valor': valor,
        'valorTotal': valor_total,
        'lucroProjecao': lucro_projecao
    }

def prefixado(valor, taxa_contratada, meses, imposto=True):
    procentagem = taxa_contratada
    valor_total = valor * (1 + (taxa_contratada / 100 * meses))
    lucro_projecao = valor_total - valor

    if imposto:
        imposto_percentual = 0
        if meses < 6:
            imposto_percentual = 22.5
        elif meses < 12:
            imposto_percentual = 20.0
        elif meses < 24:
            imposto_percentual = 17.5
        else:
            imposto_percentual = 15.0

        imposto_valor = lucro_projecao * (imposto_percentual / 100)
        lucro_projecao -= imposto_valor
        valor_total -= imposto_valor

    return {
        'procentagem': procentagem,
        'valor': valor,
        'valorTotal': valor_total,
        'lucro': lucro_projecao
    }