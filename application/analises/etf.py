from application import db, titulos, tipos, carteiras, ativos, despesas, taxas, riscos


def analisa_etf(ativo, titulo, valor, meses, pontos):
    if ativo:
        pontos = 0
        titulo['preco'] = titulo['preco']
        pontos += 1

        # Restante do código em que você pode calcular os pontos, comprar, vender e lucro

        return {
            "pontos": pontos,
            "comprar": True,
            "vender": True,
            "lucro": "10 brl",
            "lucro_porcentagem": "5%"
        }

    return {'dados': 'sem dados'}
