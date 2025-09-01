import telebot
from telebot import types
import time

# यहाँ आपके बॉट का API टोकन
API_TOKEN = '8265470620:AAHxxT93B2NWVZujL4RZJsrU27Vre9NDb14'
bot = telebot.TeleBot(API_TOKEN)

# यहाँ अपने चैनल के username डालें
CHANNEL_1_USERNAME = '@adult_gril'
CHANNEL_2_USERNAME = '@neetphysics_by_spx'

def is_member(chat_id, user_id):
    try:
        member1 = bot.get_chat_member(chat_id=CHANNEL_1_USERNAME, user_id=user_id)
        is_member1 = member1.status in ['member', 'creator', 'administrator']
        
        member2 = bot.get_chat_member(chat_id=CHANNEL_2_USERNAME, user_id=user_id)
        is_member2 = member2.status in ['member', 'creator', 'administrator']
        
        return is_member1 and is_member2
    except Exception as e:
        print(f"Error checking membership: {e}")
        return False

@bot.message_handler(content_types=['text', 'photo', 'video', 'document', 'audio'])
def handle_message(message):
    user_id = message.from_user.id
    
    if not is_member(message.chat.id, user_id):
        try:
            bot.set_message_reaction(message.chat.id, message.message_id, reaction="✅")
            
            markup = types.InlineKeyboardMarkup()
            markup.row(
                types.InlineKeyboardButton("Subscribe 1", url=f"https://t.me/{CHANNEL_1_USERNAME.strip('@')}"),
                types.InlineKeyboardButton("Subscribe 2", url=f"https://t.me/{CHANNEL_2_USERNAME.strip('@')}")
            )
            markup.row(
                types.InlineKeyboardButton("Twitter", url=f"https://x.com/tradershiva1?t=QRVkNJJIYzAfppHBaUA35A&s=09")
            )
            
            welcome_text = "to write in the chat,\nyou need to subscribe to the channels(s):"
            sent_message = bot.send_message(
                message.chat.id, 
                welcome_text,
                reply_markup=markup,
                reply_to_message_id=message.message_id
            )
            
            time.sleep(1)
            bot.delete_message(message.chat.id, message.message_id)

        except Exception as e:
            print(f"Error handling message: {e}")
    else:
        pass

bot.polling()
