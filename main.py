import telebot
import random

API_TOKEN = "8720549902:AAE8ZrWDpr5zozYeGqntItudqgd-RshbDKE"
bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой bot_globalwarmingBot. Напиши что-нибудь!")


@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")


@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


@bot.message_handler(commands=['emoji'])
def send_emoji(message):
    emo = ["🔥", "🤗", "😎", "👍", "🎉"]
    bot.reply_to(message, random.choice(emo))


# Эхо работает только для сообщений без "/"
@bot.message_handler(func=lambda message: not message.text.startswith('/'))
def echo_all(message):
    bot.reply_to(message, message.text)


bot.polling()

