# pylint: disable=missing-docstring,broad-exception-caught

import telebot

from config import TOKEN, currencies
from extensions import CurrencyConverter, APIException

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def start_help_handler(message: telebot.types.Message):
    strings = (
        'Введите команду боту в следующем формате:',
        '<наименование валюты> <в какую валюту перевести> <количество валюты>',
        '/help - справка',
        '/values - список доступных валют'
    )
    bot.reply_to(message, text='\n'.join(strings))

@bot.message_handler(commands=['values'])
def values_handler(message: telebot.types.Message):
    text = 'Доступные валюты:'
    for cur in currencies:
        text = '\n'.join((text, cur))
    bot.reply_to(message, text=text)

@bot.message_handler(content_types=['text'])
def convert(message: telebot.types.Message):
    try:
        base, quote, amount = CurrencyConverter.parse_message(message=message)
        result = CurrencyConverter.get_price(base=base, quote=quote, amount=amount)
    except APIException as ae:
        bot.send_message(message.chat.id, text=f'Ошибка пользователя...\n{ae}')
    except Exception as e:
        bot.send_message(message.chat.id, text=f'Не удалось выполнить запрос...\n{e}')
    else:
        result_msg = f'{amount:.2f} {base} по текущему курсу Банка России = {result:.2f} {quote}'
        bot.send_message(message.chat.id, text=result_msg)

bot.polling()
