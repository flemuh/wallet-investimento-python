from application import db, titulos, tipos, carteiras, ativos, despesas, taxas, riscos


def analisa_fundo(ativo, titulo, valor, meses, pontos):
    return {
        'procentagem': ativo['procentagem'],
        'valor': valor,
        'valorTotal': valor * (1 + (ativo['procentagem'] / 100)),
        'lucroProjecao': valor * (ativo['procentagem'] / 100)
    }
