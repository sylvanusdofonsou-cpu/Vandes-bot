import telebot
import os

TOKEN = 8287383105:AAH_DoJb7PR-F8lafnx8TLa6WzzK6t0dUd4

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🤖 VANDES EST CONNECTÉ !")

@bot.message_handler(commands=['signal'])
def signal(message):
    bot.send_message(message.chat.id, "📊 Aucun signal pour le moment")

print("VANDES EN LIGNE...")
bot.polling()
