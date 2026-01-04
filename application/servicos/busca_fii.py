import requests
from application.servicos.pontos import calcular_pontos
from bs4 import BeautifulSoup
import re

def busca_fii_dados(url):

    dados_fii = {}

    header = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
        "X-Requested-With": "XMLHttpRequest"
    }
    Fii = ['whgr11', 'HGLG11', 'KNRI11', 'MXRF11', 'VGIP11', 'RZAT11', 'CPTS11', 'XPML11', 'PVBI11',
           'HGCR11', 'KNSC11', 'KNCR11', 'HABT11', 'XPLG11', 'HFRU11', 'KNIP11', 'HCTR11',
           'IRDM11', 'AIEC11', 'ALUP11', 'ABCP11', 'DIVO11', 'ARCT11',
           'VGHF11', 'VISC11', 'RSRR11', 'KNR11', 'VILG11', 'HGRU11', 'BRCO11'
           , 'HGBS11', 'LVBI11', 'FGAA11', 'MALL11', 'JSRE11'
           , 'HGRE11']


    for symbol in Fii:
        url_fii = url + symbol
        print('buscando url ' + url_fii)
        try:
            response = requests.get(url_fii, headers=header)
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

            # Liquidez média diária
            liquidez_element = soup.find('span', string='Liquidez média diária')
            liquidez_value_element = liquidez_element.find_next('strong', class_='value')
            liquidez = float(liquidez_value_element.get_text(strip=True).replace('R$', '').replace('.', '').replace(',', '.')) if liquidez_value_element else None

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

            # Rendimento Médio (24M)
            rendimento_24m_element = soup.select_one('strong.value:contains("R$")')
            rendimento_24m = float(rendimento_24m_element.get_text(strip=True).replace('R$', '').replace(',', '.')) if rendimento_24m_element else None

            # Taxas Administração
            taxas_administracao_element = soup.select_one('div:has(span:contains("Taxas Administração")) strong.value')
            taxas_administracao = float(taxas_administracao_element.get_text(strip=True).replace('% a.a', '').replace('-', '0').replace(',', '.')) / 100 if taxas_administracao_element else None

            # Patrimônio
            patrimonio_element = soup.find('span', class_='sub-title', string='Patrimônio')
            patrimonio_value_element = patrimonio_element.find_next('span', class_='sub-value')
            patrimonio = float(patrimonio_value_element.get_text(strip=True).replace('R$ ', '').replace('.', '')) if patrimonio_value_element else None

            # Valor Patrimonial por Cota
            valor_patrimonial_cota_element = soup.find('h3', class_='title', string='Val. patrimonial p/cota')
            valor_patrimonial_cota_value_element = valor_patrimonial_cota_element.find_next('strong', class_='value')
            valor_patrimonial_cota = float(valor_patrimonial_cota_value_element.get_text(strip=True).replace('R$', '').replace(',', '.')) if valor_patrimonial_cota_value_element else None

            # P/VP
            p_vp_element = soup.select_one('h3.title:contains("P/VP") + strong.value')
            p_vp = float(p_vp_element.get_text(strip=True).replace(',', '.')) if p_vp_element else None

            # Valor de Mercado
            valor_mercado_element = soup.select_one('span.sub-title:contains("Valor de mercado") + span.sub-value')
            valor_mercado = float(valor_mercado_element.get_text(strip=True).replace('R$ ', '').replace('.', '')) if valor_mercado_element else None

            # Valor em Caixa
            valor_em_caixa_element = soup.select_one('h3.title:contains("Valor em caixa") + strong.value')
            valor_em_caixa = float(valor_em_caixa_element.get_text(strip=True).replace(',', '.')) if valor_em_caixa_element else None

            # Último Rendimento
            ultimo_rendimento_element = soup.select_one('span.card-title:has(i.material-icons:contains("today")) + div.info strong.value')
            ultimo_rendimento = float(ultimo_rendimento_element.get_text(strip=True).replace(',', '.')) if ultimo_rendimento_element else None

            # Próximo Rendimento
            # proximo_rendimento_element = soup.select_one('span.card-title:has(i.material-icons:contains("insert_invitation")) + div.info strong.value')
            # proximo_rendimento = float(proximo_rendimento_element.get_text(strip=True).replace(',', '.')) if proximo_rendimento_element else None

            # Total de Negociações
            total_negociacoes_element = soup.select_one('div.dy-area-chart b.d-block.fs-2.fw-900.uppercase:contains("Total") + span')
            total_negociacoes_text = total_negociacoes_element.get_text(strip=True)

            # Use regex para remover caracteres não numéricos
            total_negociacoes_text_cleaned = re.sub(r'[^0-9]', '', total_negociacoes_text)

            total_negociacoes = int(total_negociacoes_text_cleaned) if total_negociacoes_text_cleaned else None

            # Volume Total (R$)
            volume_total_element = soup.select_one('div.dy-area-chart b.d-block.fs-2.fw-900.uppercase:contains("Volume (R$)") + span')
            volume_total = float(volume_total_element.get_text(strip=True).replace('R$', '').replace('.', '').replace(',', '.')) if volume_total_element else None

            # DY CAGR (3 anos)
            dy_cagr_3_anos_element = soup.select_one('h3.title:contains("DY CAGR (3 anos)") + strong.value')
            dy_cagr_3_anos = float(dy_cagr_3_anos_element.get_text(strip=True).replace('-', '0').replace(',', '.')) if dy_cagr_3_anos_element else None

            # Número de Cotas
            numero_cotas_element = soup.select_one('span.sub-title:contains("Nº de Cotas") + span.sub-value')
            numero_cotas = int(numero_cotas_element.get_text(strip=True).replace('.', '')) if numero_cotas_element else None

            # Rendimento Médio Mensal (24M)
            rendimento_medio_mensal_title_element = soup.find('span', class_='title', string='REND. MÉD. (24M)')

            # Encontre o elemento strong que contém o valor do rendimento mensal médio (24M)
            rendimento_medio_mensal_24m_element = rendimento_medio_mensal_title_element.find_next('strong', class_='value')

            # Obtenha o texto do valor
            rendimento_medio_mensal_24m_text = rendimento_medio_mensal_24m_element.get_text(strip=True)

            # Converta o valor para float
            rendimento_medio_mensal_24m = float(rendimento_medio_mensal_24m_text.replace(',', '.')) if rendimento_medio_mensal_24m_text else None

            # Limitar o valor para três casas decimais
            rendimento_medio_mensal_24m = float(rendimento_medio_mensal_24m_text.replace(',', '.')[0:10]) if rendimento_medio_mensal_24m_text else None

            dados_fii[symbol] = {
                'ativo_pontos_compra': 0,
                'ativo_pontos_venda': 0,
                'ativo_taxa_administracao': taxas_administracao,
                'ativo_nome': symbol,
                'ativo_valor_atual': valor_atual,
                'ativo_valorizacao_12meses': valorizacao_12meses,
                'ativo_dividendo_yield': dividendo_yield,
                'ativo_liquidez_media_diaria': liquidez,
                'ativo_numero_contratos': numero_contratos,
                'ativo_participacao_ibov': participacao_ibov,
                'ativo_tomador': tomador,
                'ativo_doador': doador,
                'ativo_numero_acoes_alugadas': numero_acoes_alugadas,
                'ativo_volume': volume,
                'ativo_data_com': data_com,
                'ativo_rendimento_medio_mensal_24m': rendimento_medio_mensal_24m,
                'ativo_valor_patrimonial_cota': valor_patrimonial_cota,
                'ativo_patrimonio': patrimonio,
                'ativo_p_vp': p_vp,
                'ativo_valor_mercado': valor_mercado,
                'ativo_valor_em_caixa': valor_em_caixa,
                'ativo_ultimo_rendimento': ultimo_rendimento,
                # 'ativo_proximo_rendimento': proximo_rendimento,
                'ativo_dy_cagr_3_anos': dy_cagr_3_anos,
                'ativo_num_cotas': numero_cotas,
                'ativo_total_negociacoes': total_negociacoes,
                'ativo_total_negociacoes_volume_total': volume_total
            }

            dados_fii[symbol] = calcular_pontos(dados_fii[symbol], 'fii')
        except requests.exceptions.RequestException as e:
            print(f"Ocorreu um erro na requisição para a ação {symbol}: {e}")

    return dados_fii