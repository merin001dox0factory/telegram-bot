import telebot
from telebot import types

bot = telebot.TeleBot('8411439007:AAH04TQdOfJ9rrIwbDkKHy9fPyeayDUyuJ8')


@bot.message_handler(commands=['start'])
def main(message):
    bot.send_message(message.chat.id, f'привет {message.from_user.first_name} введите "/cmd" для выбора опций ')


button_url = types.InlineKeyboardButton(text="погода", url="https://yandex.ru/pogoda/ru")
button_callback = types.InlineKeyboardButton(text="новости", url="https://lenta.ru")
markup = types.InlineKeyboardMarkup()

markup.add(button_url, button_callback)
@bot.message_handler(commands=['cmd'])
def send_welcome(message):
    bot.send_message(message.chat.id, "Выберите опцию:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "some_data":
        bot.answer_callback_query(call.id, "Вы нажали на кнопку!")
        bot.send_message(call.message.chat.id, "Вы выбрали опцию с данными.")
    else:
        bot.answer_callback_query(call.id)


bot.polling(none_stop=True)
