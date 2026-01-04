import base64
import requests
import time
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization

API_KEY = 'N6OtZdaI5AjVbaUcBn3smAAI6cfOUvzC2gyh3CeDfGbJpL5KTPNggcImRyvXPq7u'
PRIVATE_KEY_PATH = r'C:\Users\Fernando\Documents\private_key.pem'

def load_private_key(path):
    with open(path, 'rb') as key_file:
        private_key = serialization.load_pem_private_key(
            key_file.read(),
            password=None,
            backend=default_backend()
        )
    return private_key


def sign_payload(payload, private_key):
    return base64.b64encode(private_key.sign(payload.encode('ASCII')))


# Carrega a chave privada
private_key = load_private_key(PRIVATE_KEY_PATH)


def timestamp():
    return int(time.time() * 1000)


def create_order_params(symbol, side, order_type, time_in_force, quantity, price=None):
    timestamp_value = timestamp()
    params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'timeInForce': time_in_force,
        'quantity': quantity,
        'timestamp': timestamp_value,
    }

    if price is not None:
        params['price'] = price

    payload = '&'.join([f'{param}={value}' for param, value in params.items()])
    signature = sign_payload(payload, private_key)
    params['signature'] = signature

    place_order(params)


def place_order(order_params):
    headers = {
        'X-MBX-APIKEY': API_KEY,
    }
    response = requests.post(
        'https://api.binance.com/api/v3/order',
        headers=headers,
        data=order_params,
    )
    return response.json()


def get_open_orders(symbol=None):
    timestamp_value = timestamp()
    params = {
        'timestamp': timestamp_value,
    }

    if symbol is not None:
        params['symbol'] = symbol

    payload = '&'.join([f'{param}={value}' for param, value in params.items()])
    signature = sign_payload(payload, PRIVATE_KEY_PATH)
    params['signature'] = signature

    headers = {
        'X-MBX-APIKEY': API_KEY,
    }
    response = requests.get(
        'https://api.binance.com/api/v3/openOrders',
        headers=headers,
        params=params,
    )
    return response.json()


def cancel_all_orders(symbol):
    timestamp_value = timestamp()
    params = {
        'symbol': symbol,
        'timestamp': timestamp_value,
    }

    payload = '&'.join([f'{param}={value}' for param, value in params.items()])
    signature = sign_payload(payload, PRIVATE_KEY_PATH)
    params['signature'] = signature

    headers = {
        'X-MBX-APIKEY': API_KEY,
    }
    response = requests.delete(
        'https://api.binance.com/api/v3/openOrders',
        headers=headers,
        params=params,
    )
    return response.json()


def get_price(symbol):
    params = {
        'symbol': symbol
    }

    payload = '&'.join([f'{param}={value}' for param, value in params.items()])
    signature = sign_payload(payload, PRIVATE_KEY_PATH)
    params['signature'] = signature

    headers = {
        'X-MBX-APIKEY': API_KEY,
    }
    response = requests.delete(
        'https://api.binance.com/api/v3/ticker',
        headers=headers,
        params=params,
    )
    return response.json()


def check_and_execute_strategy(symbol, current_price):
    exit()
    # busca no banco preco atual da moeda
    #
    # valide se o preco atual é menor que da hora // validando se nao é so uma liquidacao
    #     valida se preco da hora < 10% do preco atual // validando se nao é so uma liquidacao
    #         valida se preco da hora - 10% é < que preco do mes // validando se nao é so uma liquidacao
    #             se preco atual caiu 15 % no preco do mes vende


def check_to_sell(symbol, current_price):
    while True:
        try:
            # Obtém o preço atual do ativo
            current_price = get_price(str(symbol) + 'USDT')
            if current_price:

                # Implementa a lógica da estratégia com base no preço
                check_and_execute_strategy('MANTAUSDT', current_price)

                open_orders_response = get_open_orders('MANTAUSDT')

                if open_orders_response:
                    # Exemplo de uso para cancelar todas as ordens abertas
                    cancel_all_orders_response = cancel_all_orders('MANTAUSDT')

            else:
                time.sleep(1)
            time.sleep(1)
        except Exception as e:
            print(f"Ocorreu um erro: {e}")