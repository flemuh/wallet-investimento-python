import requests
from application.servicos.pontos import calcular_pontos
from bs4 import BeautifulSoup

def busca_acao_dados(url):

    dados_acao = {}

    header = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
        "X-Requested-With": "XMLHttpRequest"
    }
    Acoes = ['ITUB4', 'ITSA4', 'B3SA3', 'BPAC11', 'SANB11', 'BBSA3', 'CPFE3', 'NTCO3', 'ASAI3'
             , 'PTR4', 'TOTVS', 'PRIO3', 'ABEV3', 'AMBP3', 'ARZZ3', 'B3SA3', 'BBDC3', 'BBDC4', 'CAML3', 'CYRE3'
             , 'EGIE3', 'EQTL3', 'FLRY3', 'HYPE3', 'ITUB3', 'JHSF3', 'KLBN3', 'LREN3', 'MDIA3', 'MGLU3', 'MULT3', 'PETR3'
             , 'PETZ3', 'PSSA3', 'RADL3', 'RDOR3', 'SAPR3', 'SOJA3', 'SQIA3', 'TAEE3', 'TOTS3', 'VALE3', 'VIVA3', 'WEGE3']

    Acoes = ['ITUB4']

    for symbol in Acoes:
        url_acao = url + symbol
        try:
            response = requests.get(url_acao, headers=header)
            html = response.content
            soup = BeautifulSoup(html, 'html.parser')

            # Valor Atual
            valor_atual_element = soup.select_one('div[title="Valor atual do ativo"] strong.value')
            valor_atual = float(valor_atual_element.get_text(strip=True).replace(',', '.')) if valor_atual_element else None

            # Valorização 12 meses
            valorizacao_12meses_element = soup.select_one('div[title="Valorização no preço do ativo com base nos últimos 12 meses"] strong.value')
            valorizacao_12meses = float(valorizacao_12meses_element.get_text(strip=True).replace(',', '.').replace('%', '')) / 100 if valorizacao_12meses_element else None

            # Dividendo Yield
            dividendo_yield_element = soup.select_one('div[title="Dividend Yield com base nos últimos 12 meses"] strong.value')
            dividendo_yield = float(dividendo_yield_element.get_text(strip=True).replace(',', '.').replace('%', '')) / 100 if dividendo_yield_element else None

            # Tag Along
            tag_along_element = soup.select_one("div:has(span:contains('Tag Along')) > div > strong.value")
            tag_along = float(tag_along_element.get_text(strip=True).replace(',', '.').replace('%', '')) / 100 if tag_along_element else None

            # Liquidez média diária
            liquidez_element = soup.find_all('div', class_='info')[7].find('strong')
            liquidez = float(liquidez_element.get_text(strip=True).replace('.', '').replace(',', '.')) if liquidez_element else None

            # numero_contratos = 1.000
            numero_contratos_element = soup.find_all('div', class_='info')[14].find('strong')
            numero_contratos = float(numero_contratos_element.get_text(strip=True).replace('.', '').replace(',', '')) if numero_contratos_element else None

            # participacao_ibov = "3,303%"
            participacao_ibov_element = soup.select_one('div.info:-soup-contains("PARTICIPAÇÃO NO") strong.value')
            participacao_ibov = float(participacao_ibov_element.get_text(strip=True).replace(',', '.').replace('%', '')) / 100 if participacao_ibov_element else None

            tomador = None
            tomador_elements = soup.find_all('h3')
            for tomador_element in tomador_elements:
                if 'TOMADOR' in tomador_element.get_text() and '(média)' in tomador_element.get_text():
                    small_element = tomador_element.find('small', string='(média)')
                    if small_element:
                        tomador_value_element = small_element.find_next('strong', class_='value')
                        tomador = float(tomador_value_element.get_text(strip=True).replace(',', '.')) if tomador_value_element else None
                    break


            doador = None
            doador_elements = soup.find_all('h3')
            for doador_element in doador_elements:
                if 'DOADOR' in doador_element.get_text() and '(média)' in doador_element.get_text():
                    small_element = doador_element.find('small', string='(média)')
                    if small_element:
                        doador_value_element = small_element.find_next('strong', class_='value')
                        doador = float(doador_value_element.get_text(strip=True).replace(',', '.')) if doador_value_element else None

            numero_acoes_alugadas_element = soup.find('h3', string='Nº DE AÇÕES ALUGADAS (dia)').find_next('strong', class_='value')
            numero_acoes_alugadas = float(numero_acoes_alugadas_element.get_text(strip=True).replace('.', '').replace(',', '')) if numero_acoes_alugadas_element else None


            volume = soup.find('h3', string='VOLUME (dia)').find_next('strong', class_='value')
            volume = float(volume.get_text(strip=True).replace('.', '').replace(',', '')) if volume else None


            # data_com = '21/10/2016'
            data_com = soup.select_one('.card-body .w-xs-30.w-sm-33.w-md-auto strong')
            data_com = data_com.get_text(strip=True) if data_com else None

            dados_acao[symbol] = {
                'ativo_pontos_compra': 0,
                'ativo_pontos_venda': 0,
                'ativo_nome': symbol,
                'ativo_valor_atual': valor_atual,
                'ativo_valorizacao_12meses': valorizacao_12meses,
                'ativo_dividendo_yield': dividendo_yield,
                'ativo_tag_along': tag_along,
                'ativo_liquidez_media_diaria': liquidez,
                'ativo_numero_contratos': numero_contratos,
                'ativo_participacao_ibov': participacao_ibov,
                'ativo_tomador': tomador,
                'ativo_doador': doador,
                'ativo_numero_acoes_alugadas': numero_acoes_alugadas,
                'ativo_volume': volume,
                'ativo_data_com': data_com
            }
            dados_acao[symbol] = calcular_pontos(dados_acao[symbol], 'acao')
        except requests.exceptions.RequestException as e:
            print(f"Ocorreu um erro na requisição para a ação {symbol}: {e}")

    return dados_acao

