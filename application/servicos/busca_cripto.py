import requests
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import time


def get_crypto_data(url, symbol, symbolTrade, interval, start, end=None):
    time.sleep(1)
    dados_cripto = {}

    periods = {
        'current': '',
        '1h_ago': {'hours': 1},
        '1d_ago': {'days': 1},
        '1w_ago': {'weeks': 1},
        '1m_ago': {'months': 1},
        '1y_ago': {'years': 1}
    }

    try:
        for period, offset in periods.items():
            request_url = f'{url}{symbol + symbolTrade}&interval={interval}&limit=1'

            if offset:
                if 'months' in offset:
                    start_time = datetime.strptime(start, '%Y-%m-%d') - relativedelta(months=1)

                if 'days' in offset:
                    start_time = datetime.strptime(start, '%Y-%m-%d') - relativedelta(days=1)

                if 'years' in offset:
                    start_time = datetime.strptime(start, '%Y-%m-%d') - relativedelta(years=1)

                if 'weeks' in offset:
                    start_time = datetime.strptime(start, '%Y-%m-%d') - relativedelta(weeks=1)

                if 'hours' in offset:
                    start_time = datetime.strptime(start, '%Y-%m-%d') - relativedelta(hours=1)

                start_time_unix = int(start_time.timestamp()) * 1000
                request_url += f'&startTime={start_time_unix}'

                if end:
                    end_time = datetime.strptime(end, '%Y-%m-%d')
                    end_time_unix = int(end_time.timestamp()) * 1000
                    request_url += f'&endTime={end_time_unix}'

                requisicao = requests.get(request_url)
                requisicao = requisicao.json()

                if requisicao and isinstance(requisicao, list) and len(requisicao) > 0:
                    dados_cripto[period] = {
                        'ativo_nome': symbol,
                        'ativo_valor_atual': requisicao[0][4],  # Assume o preço de fechamento
                    }
                else:
                    print(f"Elemento {symbol} não encontrado para o período {period}")

                time.sleep(1)  # Adicione este comando para esperar 1 segundo

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

    return dados_cripto


def get_all_crypto_prices(url, symbols, symbolTrade, interval, start_date, end_date=None):
    all_prices = {}
    for symbol in symbols:
        # Obtém os dados para cada período
        crypto_data = get_crypto_data(url, symbol, symbolTrade, interval, start_date, end_date)
        for period, offset in {'current': '', '1h_ago': {'hours': 1}, '1d_ago': {'days': 1}, '1w_ago': {'weeks': 1},
                               '1m_ago': {'months': 1}, '1y_ago': {'years': 1}}.items():
            if period in crypto_data:
                prices_dict = {
                    'simbolo': symbol,
                    'periodo': period,
                    'preco': crypto_data[period]['ativo_valor_atual'],
                }
                if symbol not in all_prices:
                    all_prices[symbol] = {}
                all_prices[symbol][period] = prices_dict

    return all_prices


def busca_cripto_dados(url_binance):
    symbolTrade = 'USDT'
    interval = '1m'
    start_date = '2024-01-15'
    symbols = [
        'BTC', 'ADA', 'ARB', 'BONK', 'BTC', 'DASH', 'DOT', 'DENT', 'CAKE', 'ETH', 'AVAX', 'AVA', 'FLOW', 'HOT', 'IRIS', 'LINK', 'LUNA', 'LUNC'
        , 'MANA', 'ORDI', 'SAND', 'SC', 'QI', 'SUSHI', 'T', 'BCH', 'TIA', 'UNI', 'VET', 'XEC', 'XLM', 'LTC', 'SOL', 'ATOM', 'ICP', 'NEAR'
        , 'OP', 'ETC', '1000SATS', 'FTM', 'SUI', 'OSMO', 'ASTR', 'COMP', 'INJ', 'PERP', 'XRP', 'ACE', 'XMR'
        , 'MKR', 'PHB', 'JST', 'C98', 'RAY', 'DGB', 'ONE', 'KP3R', 'ETC', 'BCH', 'ARPA', 'ZEC', 'DATA', 'ETH'
        , 'LTC', 'AAVE', 'SEI', 'TRB', 'XAI', 'BONK'
    ]
    all_prices = get_all_crypto_prices(url_binance, symbols, symbolTrade, interval, start_date)
    return all_prices
