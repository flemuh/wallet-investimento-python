import requests
from application.servicos.pontos import calcular_pontos
from bs4 import BeautifulSoup

def busca_bdr_dados(url):

    dados_bdr = {}

    header = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
        "X-Requested-With": "XMLHttpRequest"
    }
    bdrS = ['bief39']

    for symbol in bdrS:
        url_acao = url + symbol
        try:
            response = requests.get(url_acao, headers=header)
            html = response.content
            soup = BeautifulSoup(html, 'html.parser')

            # Initialize all variables with None
            valor_atual = None
            valorizacao_12meses = None
            liquidez = None
            tomador = None
            doador = None
            numero_bdrs_alugadas = None
            volume = None
            dividendo_yield = None
            numero_contratos = None
            ativo_min_52_semanas = None
            ativo_max_52_semanas = None

            # Valor Atual
            valor_atual_element = soup.select_one('div[title="Valor atual do ativo"] strong.value')
            if valor_atual_element:
                valor_atual = float(valor_atual_element.get_text(strip=True).replace(',', '.')) if valor_atual_element else None

            # Valorização 12 meses
            valorizacao_12meses_element = soup.select_one('div[title="Valorização no preço do ativo com base nos últimos 12 meses"] strong.value')
            if valorizacao_12meses_element:
                valorizacao_12meses = float(valorizacao_12meses_element.get_text(strip=True).replace(',', '.').replace('%', '')) / 100 if valorizacao_12meses_element else None

            # Dividendo Yield
            dividendo_yield_element = soup.select_one('div[title="Dividend Yield com base nos últimos 12 meses"] strong.value')
            dividendo_yield = None
            if dividendo_yield_element:
                dividendo_yield = float(dividendo_yield_element.get_text(strip=True).replace(',', '.').replace('%', '')) / 100

            # Liquidez média diária
            liquidez_element = soup.find_all('div', class_='info')[7].find('strong')
            if liquidez_element:
                liquidez = float(liquidez_element.get_text(strip=True).replace('.', '').replace(',', '.')) if liquidez_element else None


            tomador_elements = soup.find_all('h3')
            if tomador_elements:
                for tomador_element in tomador_elements:
                    if 'TOMADOR' in tomador_element.get_text() and '(média)' in tomador_element.get_text():
                        small_element = tomador_element.find('small', string='(média)')
                        if small_element:
                            tomador_value_element = small_element.find_next('strong', class_='value')
                            tomador = float(tomador_value_element.get_text(strip=True).replace(',', '.')) if tomador_value_element else None
                        break


            doador_elements = soup.find_all('h3')
            if doador_elements:
                for doador_element in doador_elements:
                    if 'DOADOR' in doador_element.get_text() and '(média)' in doador_element.get_text():
                        small_element = doador_element.find('small', string='(média)')
                        if small_element:
                            doador_value_element = small_element.find_next('strong', class_='value')
                            doador = float(doador_value_element.get_text(strip=True).replace(',', '.')) if doador_value_element else None

            # Encontrar o elemento que contém o título desejado
            titulo_desejado = soup.find('h3', string='Nº DE AÇÕES ALUGADAS (dia)')
            # Verificar se o elemento foi encontrado
            if titulo_desejado:
                # Encontrar o elemento strong dentro do título
                numero_bdrs_alugadas_element = titulo_desejado.find_next('strong', class_='value')

                # Verificar se o elemento foi encontrado
                if numero_bdrs_alugadas_element:
                    numero_bdrs_alugadas = float(numero_bdrs_alugadas_element.get_text().replace(',', ''))  # Remover vírgulas e converter para float
                    print("Número de bdrs alugadas:", numero_bdrs_alugadas)
                else:
                    print("Elemento 'strong' não encontrado dentro do título.")
            else:
                print("Título não encontrado.")

            volume = soup.find('h3', string='VOLUME (dia)').find_next('strong', class_='value')
            if volume:
                volume = float(volume.get_text(strip=True).replace('.', '').replace(',', '')) if volume else None

            numero_contratos_elements = soup.find_all('h3')
            if numero_contratos_elements:
                for numero_contratos_element in numero_contratos_elements:
                    if 'Nº DE CONTRATOS' in numero_contratos_element.get_text():
                            numero_contratos_element = numero_contratos_element.find_next('strong', class_='value')
                            numero_contratos = float(numero_contratos_element.get_text(strip=True).replace(',', '.')) if numero_contratos_element else None

            # Encontrar o elemento que contém o título "Min. 52 semanas"
            min_52_semanas_element = soup.find('h3', string='Min. 52 semanas')

            # Verificar se o elemento foi encontrado
            if min_52_semanas_element:
                # Encontrar o valor dentro do elemento
                ativo_min_52_semanas = min_52_semanas_element.find_next('strong', class_='value').get_text()
            else:
                ativo_min_52_semanas = "Valor não encontrado"

            # Encontrar o elemento que contém o título "Máx. 52 semanas"
            max_52_semanas_element = soup.find('h3', string='Máx. 52 semanas')

            # Verificar se o elemento foi encontrado
            if max_52_semanas_element:
                # Encontrar o valor dentro do elemento
                ativo_max_52_semanas = max_52_semanas_element.find_next('strong', class_='value').get_text()
            else:
                ativo_max_52_semanas = "Valor não encontrado"


            dados_bdr[symbol] = {
                'ativo_pontos_compra': 0,
                'ativo_pontos_venda': 0,
                'ativo_nome': symbol,
                'ativo_numero_contratos': numero_contratos,
                'ativo_valor_atual': valor_atual,
                'ativo_valorizacao_12meses': valorizacao_12meses,
                'ativo_liquidez_media_diaria': liquidez,
                'ativo_tomador': tomador,
                'ativo_doador': doador,
                'ativo_numero_bdrs_alugadas': numero_bdrs_alugadas,
                'ativo_volume': volume,
                'ativo_min_52_semanas':ativo_min_52_semanas,
                'ativo_max_52_semanas':ativo_max_52_semanas,
                'ativo_dividendo_yield': dividendo_yield
            }

            dados_bdr[symbol] = calcular_pontos(dados_bdr[symbol], 'bdr')
        except requests.exceptions.RequestException as e:
            print(f"Ocorreu um erro na requisição para a ação {symbol}: {e}")

    return dados_bdr

# Print missing elements or "Valor não encontrado"
def print_or_missing(value, label):
    if value is None:
        print(f"{label}: Valor não encontrado")
    else:
        print(f"{label}: {value}")