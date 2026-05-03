import telebot
import base


bot = telebot.TeleBot (base.TOKEN)

print ("bot created")

@bot.message_handler (commands=["start"])
def send_message (massage):
    for i in range (50):
        bot.reply_to (massage, "welcome to my bot")

@bot.message_handler (commands=["help", "need"])
def send_message (message):
    bot.send_message (message.chat.id, "for support calling 1544")

@bot.message_handler (commands=["news"])
def send_message (message):
    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    first_btn = telebot.types.InlineKeyboardButton (text="fotmab", url="https://www.fotmob.com/")
    send_btn = telebot.types.InlineKeyboardButton (text="join grup", url="https://t.me/+YqrjiG2V6kEwODM8")
    markup.add (first_btn, send_btn)
    bot.send_message (message.chat.id, "select one option", reply_markup=markup)

@bot.message_handler (commands=["menu"])
def send_message (message):
    markup = telebot.types.ReplyKeyboardMarkup()
    first_btn = telebot.types.KeyboardButton ("contact us")
    srcond_btn = telebot.types.KeyboardButton ("abutes")
    third_btn = telebot.types.KeyboardButton ("<")
    markup.add (first_btn, srcond_btn, third_btn)
    bot.send_message (message.chat.id, "select one option", reply_markup=markup)

@bot.message_handler (func=lambda messsage: True)
def send_message (message):
    if message.text == 'contact us':
        email = "test@gamil.com"
        mobile_phone = "09123456789"
        info = {"email":email, "mobile":mobile_phone}
        bot.send_message (message.chat.id, info)
    elif message.text == 'abutes':
        bot.send_message (message.chat.id, "my name is ilya")
    elif message.text == '<':
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message (message.chat.id, "back to home", reply_markup=markup)
    else:
        bot.send_message (message.chat.id, "ERROR")

@bot.message_handler ()
def send_message (message):
    if message.text == "hi" or "hello":
        bot.send_message (message.chat.id, "hello")

if __name__ == "__main__":
    bot.infinity_polling()