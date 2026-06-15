import telebot

TOKEN = '8363168748:AAHVhcLPkOQTZ5OJEPm_nXYmgiUbyETFSTY'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك! البوت جاهز ويعمل الآن.")

bot.polling()
