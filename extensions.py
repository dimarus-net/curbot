# pylint: disable=missing-docstring

import json
import requests

from config import currencies, CUR_API_URL

class APIException(Exception):
    pass

class CurrencyConverter:

    @staticmethod
    def parse_message(message: str) -> tuple[str, str, float]:
        msg_args = message.text.split()
        if len(msg_args) != 3:
            raise APIException('Некорректный формат запроса, для справки введите /help')
        base_name = msg_args[0].lower().capitalize()
        base = currencies.get(base_name, 'not_found')
        if base == 'not_found':
            raise APIException(f'Задана недоступная валюта "{base_name}", для справки введите /values')
        quote_name = msg_args[1].lower().capitalize()
        quote = currencies.get(quote_name, 'not_found')
        if quote == 'not_found':
            raise APIException(f'Задана недоступная валюта "{quote_name}", для справки введите /values')
        try:
            amt_str = msg_args[2]
            amount = round(float(amt_str), 2)
        except ValueError as e:
            raise APIException(f'Некорректное количество валюты "{amt_str}", для справки введите /help') from e
        return base, quote, amount

    @staticmethod
    def get_price(base: str, quote: str, amount: float) -> float:
        r = requests.get(CUR_API_URL, timeout=5)
        values = json.loads(r.content)
        return round(amount * values['Valute'].get(base, {}).get('Value', 1) / values['Valute'].get(quote, {}).get('Value', 1), 2)
