import requests
from datetime import datetime
from bs4 import BeautifulSoup

def extrair_dados_tabela(html):
    hoje = datetime.today()
    year = hoje.year  # Get the current year
    monthly_totals = {str(year): {}}  # Initialize an empty dictionary for the current year

    soup = BeautifulSoup(html, 'html.parser')
    # Find the table element
    table = soup.find('table', class_='table-all__value')

    # Find all rows in the table (except the header row)
    rows = table.find_all('tr')[1:]

    # Loop through each row to extract the data and update the monthly_totals dictionary
    for row in rows:
        # Find all data cells in the row
        cells = row.find_all('td')

        # Check if there is data available for the current year
        has_data = False
        for i, cell in enumerate(cells[1:], start=1):
            if i <= 12:
                month = str(i)
                value = cell.text.strip().replace(',', '.')
                try:
                    monthly_totals[str(year)][month] = float(value)  # Store the value directly as a dictionary value
                    has_data = True
                except Exception as e:
                    monthly_totals[str(year)][month] = float(0)  # Fill missing months with 0

        if has_data:
            year -= 1
            monthly_totals[str(year)] = {}  # Initialize an empty dictionary for the previous year

    return monthly_totals


def busca_selic_dados(url):
    dados_selic = {}
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'pt-BR,pt;q=0.8,en-US;q=0.5,en;q=0.3',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    }
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            html = response.content
            dados_tabela = extrair_dados_tabela(html)
            confianca_total = calcular_confianca(dados_tabela)
            ativo_porcentagem = 0
            for year in dados_tabela:
                for month in dados_tabela[year]:
                    ativo_porcentagem += dados_tabela[year][month]
                break

            dados_selic['selic'] = {
                'ativo_nome': 'selic',
                'ativo_porcentagem': ativo_porcentagem,
                'confianca': confianca_total,
            }
        else:
            print(f"Erro ao fazer a requisição. Código de status: {response.status_code}")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

    return dados_selic


def calcular_confianca(dados_tabela):
    confianca = 0
    data_points = 0

    # Get the current year and the previous year
    years = sorted(dados_tabela.keys(), reverse=True)
    current_year = years[0]
    previous_year = years[1]

    for month in dados_tabela[current_year].keys():
        data_points += 0.025
        taxa_atual = dados_tabela[current_year][month]
        taxa_ano_anterior = dados_tabela[previous_year].get(month, 0)

        if taxa_atual > taxa_ano_anterior:
            confianca += 1
        elif taxa_atual < taxa_ano_anterior:
            confianca -= 0.5

    confianca_ratio = confianca / data_points
    return confianca_ratio