from application import db, titulos, tipos, carteiras, ativos, despesas, taxas, riscos

def analisa_acao(ativo, titulo, valor, meses, pontos):
    if ativo:
        pontos = 0
        titulo['preco'] = titulo['preco']

        # Restante do código em que você pode calcular os pontos.py, comprar, vender e lucro

        return {
            "pontos": pontos,
            "comprar": True,
            "vender": True,
            "lucro": "10 brl",
            "lucro_porcentagem": "5%"
        }

    return {'dados': 'sem dados'}