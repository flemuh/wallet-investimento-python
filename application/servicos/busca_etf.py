# Import necessary libraries
import requests
import random
import time
from application.servicos.pontos import calcular_pontos
from bs4 import BeautifulSoup
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager

# Define a function to retrieve ETF data
def busca_etf_dados(url):
    dados_etf = {}
    # ETFS = ['bova11', 'small11', 'ivvb11', 'hash11', 'xbox11', 'tecb11', 'xpx11', 'smab11', 'pibb11', 'ecoo11', 'find11',
    #         'divo11', 'brax11', 'bovv11', 'alug11', 'isahe', 'gold', 'trust', 'etfgold11', 'biau39', 'aura33']

    ETFS = ['bova11']


    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:91.0) Gecko/20100101 Firefox/91.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.159 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/93.0.961.38",
        "Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1",
        "Mozilla/5.0 (Linux; Android 11; Pixel 4) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.159 Mobile Safari/537.36",
        # Adicione mais User-Agents aqui
    ]

    # Set up the WebDriver (make sure you have the appropriate driver installed)
    driver = webdriver.Chrome(ChromeDriverManager().install())

    for symbol in ETFS:
        try:
            # Construct the URL for the ETF
            url_acao = url + symbol
            driver.get(url_acao)

            # Wait for the dynamic content to load (you might need to adjust the wait time)
            time.sleep(1)

            # Get the page source after dynamic content has loaded
            page_source = driver.page_source

            # Use BeautifulSoup to parse the page source
            soup = BeautifulSoup(page_source, 'html.parser')

            # Initialize variables
            valor_atual = None
            valorizacao_12meses = None
            liquidez = None
            tomador = None
            doador = None
            numero_etfs_alugadas = None
            volume = None
            dividendo_yield = None
            numero_contratos = None
            ativo_min_52_semanas = None
            ativo_max_52_semanas = None

            # Find divs with title "Valor atual do ativo" (redundant?)
            valor_atual_divs = soup.find_all('div', title='Valor atual do ativo')

            for div in valor_atual_divs:
                # Extract data from the div
                valor_atual_title = div.find('h3', class_='title').text
                valor_atual = div.find('strong', class_='value').text

            # Extract "Valorização 12 meses"
            valorizacao_12meses_element = soup.select_one('div[title="Valorização no preço do ativo com base nos últimos 12 meses"] strong.value')
            if valorizacao_12meses_element:
                valorizacao_12meses = float(valorizacao_12meses_element.get_text(strip=True).replace(',', '.').replace('%', '')) / 100 if valorizacao_12meses_element else None

            # Extract "Número de cotistas"
            cotistas_value = 0
            cotistas_element = soup.select_one('h3.title:contains("Nº de cotistas") + strong.value')
            if cotistas_element:
                cotistas_value = float(cotistas_element.text)

            # Extract "DATA DE INÍCIO"
            data_inicio_value = None
            data_inicio_element = soup.find('h3', string='Data de início')
            if data_inicio_element:
                data_inicio_value = data_inicio_element.find_next('strong', class_='value').text.strip()

            # Extract "TOMADOR" (média)
            tomador_elements = soup.find_all('h3')
            if tomador_elements:
                for tomador_element in tomador_elements:
                    if 'TOMADOR' in tomador_element.get_text() and '(média)' in tomador_element.get_text():
                        small_element = tomador_element.find('small', string='(média)')
                        if small_element:
                            tomador_value_element = small_element.find_next('strong', class_='value')
                            tomador = float(tomador_value_element.get_text(strip=True).replace(',', '.')) if tomador_value_element else None
                        break

            # Extract "DOADOR" (média)
            doador_elements = soup.find_all('h3')
            if doador_elements:
                for doador_element in doador_elements:
                    if 'DOADOR' in doador_element.get_text() and '(média)' in doador_element.get_text():
                        small_element = doador_element.find('small', string='(média)')
                        if small_element:
                            doador_value_element = small_element.find_next('strong', class_='value')
                            doador = float(doador_value_element.get_text(strip=True).replace(',', '.')) if doador_value_element else None

            # Find the element with the title "Nº DE AÇÕES ALUGADAS (dia)"
            titulo_desejado = soup.find('h3', string='Nº DE AÇÕES ALUGADAS (dia)')
            if titulo_desejado:
                numero_etfs_alugadas_element = titulo_desejado.find_next('strong', class_='value')
                if numero_etfs_alugadas_element:
                    numero_etfs_alugadas_text = numero_etfs_alugadas_element.get_text()
                    numero_etfs_alugadas = float(numero_etfs_alugadas_text.replace('.', '').replace(',', ''))

                else:
                    print("Elemento 'strong' não encontrado dentro do título.")
            else:
                print("Título não encontrado.")


            # Extract "VOLUME (dia)"
            volume = soup.find('h3', string='VOLUME (dia)').find_next('strong', class_='value')
            if volume:
                volume = float(volume.get_text(strip=True).replace('.', '').replace(',', '')) if volume else None

            # Encontre todas as divs com a classe 'info pr-md-2'
            info_divs = soup.find_all('div', class_='info pr-md-2')

            for info_div in info_divs:
                # Verifique se a div contém a palavra "administração"
                if "administração" in info_div.get_text():
                    # Encontre o elemento strong com a classe 'value' dentro da div
                    valor_tag = info_div.find('strong', class_='value')

                    if valor_tag:
                        taxa_valor = valor_tag.get_text().replace(',', '.').split()[0]
                        taxa_decimal = float(taxa_valor) / 100
                        print("Valor da taxa de administração:", taxa_decimal)
                        break
            else:
                print("Valor da taxa de administração não encontrado.")

            # Extract "Patrimônio líquido"
            patrimonio_liquido_element = soup.find('span', string='Patrimônio líquido').find_next('strong', class_='value')
            if patrimonio_liquido_element:
                patrimonio_liquido = float(patrimonio_liquido_element.get_text(strip=True).replace('R$ ', '').replace('.', ''))
                print(patrimonio_liquido)
            else:
                print("Patrimônio líquido not found.")

            # Extract "Valor ATUAL"
            valor_atual_ibov = 0
            valor_atual_ibov_element = soup.select_one('h3.title:contains("Valor ATUAL") + strong.value')

            # Extract "Total em carteira"
            total_carteira_element = soup.find('span', string='Total em carteira').find_next('strong', class_='value')
            if total_carteira_element:
                total_carteira = float(total_carteira_element.get_text(strip=True).replace('R$ ', '').replace('.', ''))
                print(total_carteira)
            else:
                print("Total em carteira not found.")


            for info_div in info_divs:
                # Verifique se a div contém a palavra "Liquidez média diária"
                if "Liquidez média diária" in info_div.get_text():
                    # Encontre o elemento strong com a classe 'value' dentro da div
                    valor_tag = info_div.find('strong', class_='value')

                    if valor_tag:
                        liquidez_valor = float(valor_tag.get_text().replace('.', '').split()[0])
                        print("Valor de liquidez média diária:", liquidez_valor)
                        break

            if valor_atual_ibov_element:
                valor_atual_ibov = valor_atual_ibov_element.text
                valor_atual_ibov = float(valor_atual_ibov.replace(',', '.'))

            # Extract "Nº DE CONTRATOS"
            numero_contratos = None
            numero_contratos_element = soup.find('h3', string='Nº DE CONTRATOS')
            if numero_contratos_element:
                numero_contratos_value = numero_contratos_element.find_next('strong', class_='value').text.strip()
                numero_contratos = int(numero_contratos_value) if numero_contratos_value else None

            # Extract "Min. 52 semanas"
            min_52_semanas_element = soup.find('h3', string='Min. 52 semanas')
            if min_52_semanas_element:
                ativo_min_52_semanas = min_52_semanas_element.find_next('strong', class_='value').get_text()
            else:
                ativo_min_52_semanas = "Valor não encontrado"

            # Extract "Máx. 52 semanas"
            max_52_semanas_element = soup.find('h3', string='Máx. 52 semanas')
            if max_52_semanas_element:
                ativo_max_52_semanas = max_52_semanas_element.find_next('strong', class_='value').get_text()
            else:
                ativo_max_52_semanas = "Valor não encontrado"

            # Store the retrieved data in the dictionary
            dados_etf[symbol] = {
                'ativo_pontos_compra': 0,
                'ativo_pontos_venda': 0,
                'ativo_nome': symbol,
                'ativo_taxa_adm': taxa_valor,
                'ativo_cotistas': cotistas_value,
                'ativo_numero_contratos': numero_contratos,
                'ativo_etfs_alugadas_dia': numero_etfs_alugadas,
                'ativo_ibov_valor': valor_atual_ibov,
                'ativo_valor_atual': valor_atual,
                'ativo_valorizacao_12meses': valorizacao_12meses,
                'ativo_liquidez_media_diaria': liquidez_valor,
                'ativo_tomador': tomador,
                'ativo_doador': doador,
                'ativo_numero_etfs_alugadas': numero_etfs_alugadas,
                'ativo_volume': volume,
                'ativo_data_inico': data_inicio_value,
                'ativo_min_52_semanas': ativo_min_52_semanas,
                'ativo_max_52_semanas': ativo_max_52_semanas,
                'ativo_dividendo_yield': dividendo_yield
            }

            # Calculate points using the 'calcular_pontos' function
            dados_etf[symbol] = calcular_pontos(dados_etf[symbol], 'etf')

        except requests.exceptions.RequestException as e:
            print(f"Ocorreu um erro na requisição para a ação {symbol}: {e}")

    # Close the WebDriver when done
    driver.quit()

    return dados_etf

