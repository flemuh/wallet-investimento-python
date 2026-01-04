from application import ativos

def analisa_cripto(ativo, titulo, valor, meses):
    valor_comprado = ativo['valor_comprado']
    valor_atual = ativo['valor_atual']

    if valor_comprado < valor_atual:
        return {
            'procentagem': ativo['procentagem'],
            'valor': valor,
            'valorTotal': valor_atual,
            'lucroProjecao': valor_atual - valor_comprado
        }
    elif valor_comprado > valor_atual:
        return {
            'procentagem': ativo['procentagem'],
            'valor': valor,
            'valorTotal': valor_atual,
            'lucroProjecao': 0
        }
