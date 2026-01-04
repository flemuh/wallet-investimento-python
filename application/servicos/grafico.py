from matplotlib import pyplot as plt


def criar_grafico_pizza(titulos):
    # Criar um dicionário para armazenar as contagens de cada tipo
    contagem_tipos = {}

    # Contar a ocorrência de cada tipo nos títulos
    for titulo in titulos:
        tipo = titulo['tipo']
        contagem_tipos[tipo] = contagem_tipos.get(tipo, 0) + 1

    # Extrair os tipos e contagens
    tipos = list(contagem_tipos.keys())
    contagens = list(contagem_tipos.values())

    # Configurar o tamanho da figura
    plt.figure(figsize=(8, 6))

    # Criar o gráfico de pizza
    plt.pie(contagens, labels=tipos, autopct='%1.1f%%', startangle=90)

    # Adicionar título
    plt.title("Gráfico de Porcentagem de Tipos")

    # Exibir o gráfico
    plt.show()