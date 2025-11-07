import telebot
from telebot import types
import os

# Bot Token - You'll get this from @BotFather
BOT_TOKEN = "8150058982:AAEaQrveopFf1KUXnSiCNjA6h-0p_BpHcNQ"

# Your Channel Details - UPDATE THESE
CHANNEL_USERNAME = "@tradingguru1409"  # e.g., @ShreyaTrading
CHANNEL_LINK = "https://t.me/tradingguru1409"  # Your channel link

# Initialize bot
bot = telebot.TeleBot(BOT_TOKEN)

# Welcome message when user starts the bot
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.from_user.first_name
    
    welcome_text = f"""
👋 Welcome {user_name}!

🎯 **About Our Trading Channel**

We help traders master copy trading tools and strategies. Our channel provides:

📊 Daily trading signals
📈 Market analysis
💡 Copy trading tutorials
🔔 Real-time alerts
📚 Educational content

Join our community to learn step-by-step trading strategies!
"""
    
    # Create inline keyboard with buttons
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    # Button to join channel
    btn_channel = types.InlineKeyboardButton(
        text="📢 Join Our Channel",
        url=CHANNEL_LINK
    )
    
    # Button for more info
    btn_info = types.InlineKeyboardButton(
        text="ℹ️ Learn More",
        callback_data="learn_more"
    )
    
    # Button for help
    btn_help = types.InlineKeyboardButton(
        text="❓ Help & Commands",
        callback_data="help"
    )
    
    markup.add(btn_channel, btn_info, btn_help)
    
    bot.send_message(
        message.chat.id,
        welcome_text,
        parse_mode='Markdown',
        reply_markup=markup
    )

# Handle /help command
@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = """
📖 **Available Commands:**

/start - Welcome message and channel info
/help - Show this help message
/about - Learn about our channel
/join - Get channel link

💬 **Need Support?**
Contact us through our channel or send a message here!
"""
    bot.send_message(message.chat.id, help_text, parse_mode='Markdown')

# Handle /about command
@bot.message_handler(commands=['about'])
def send_about(message):
    about_text = f"""
📊 **About Our Trading Channel**

We specialize in copy trading strategies and tools that help both beginners and experienced traders succeed in the market.

🎯 **What We Offer:**
• Step-by-step copy trading guides
• Live trading signals
• Market analysis and insights
• Risk management strategies
• Community support

Join {CHANNEL_USERNAME} today and start your trading journey!
"""
    
    markup = types.InlineKeyboardMarkup()
    btn_join = types.InlineKeyboardButton(
        text="📢 Join Channel",
        url=CHANNEL_LINK
    )
    markup.add(btn_join)
    
    bot.send_message(
        message.chat.id,
        about_text,
        parse_mode='Markdown',
        reply_markup=markup
    )

# Handle /join command
@bot.message_handler(commands=['join'])
def send_join(message):
    join_text = f"""
🚀 **Ready to Join?**

Click the button below to join our trading channel and get instant access to:

✅ Daily trading signals
✅ Expert market analysis
✅ Copy trading strategies
✅ Educational resources

Don't miss out on profitable opportunities!
"""
    
    markup = types.InlineKeyboardMarkup()
    btn_join = types.InlineKeyboardButton(
        text="📢 Join {CHANNEL_USERNAME}",
        url=CHANNEL_LINK
    )
    markup.add(btn_join)
    
    bot.send_message(
        message.chat.id,
        join_text,
        parse_mode='Markdown',
        reply_markup=markup
    )

# Handle callback queries from inline buttons
@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    if call.data == "learn_more":
        learn_text = f"""
📚 **Learn More About Copy Trading**

Copy trading allows you to automatically replicate the trades of experienced traders. 

**Benefits:**
✅ Learn from experts
✅ Save time on analysis
✅ Diversify your portfolio
✅ Reduce emotional trading

Join {CHANNEL_USERNAME} to discover the best copy trading tools and strategies!
"""
        markup = types.InlineKeyboardMarkup()
        btn_join = types.InlineKeyboardButton(
            text="📢 Join Channel",
            url=CHANNEL_LINK
        )
        markup.add(btn_join)
        
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=learn_text,
            parse_mode='Markdown',
            reply_markup=markup
        )
    
    elif call.data == "help":
        help_text = """
📖 **Bot Commands:**

/start - Welcome message
/help - Show help
/about - About our channel
/join - Get channel link

❓ **Questions?**
Feel free to ask anything about copy trading or our channel!
"""
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=help_text,
            parse_mode='Markdown'
        )
    
    # Answer callback to remove loading state
    bot.answer_callback_query(call.id)

# Handle any other text messages
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    response_text = f"""
Thanks for your message! 👍

For copy trading insights and signals, join our channel:
{CHANNEL_USERNAME}

Use /help to see available commands.
"""
    
    markup = types.InlineKeyboardMarkup()
    btn_join = types.InlineKeyboardButton(
        text="📢 Join Channel",
        url=CHANNEL_LINK
    )
    markup.add(btn_join)
    
    bot.send_message(
        message.chat.id,
        response_text,
        reply_markup=markup
    )

# Start the bot
if __name__ == '__main__':
    print("✅ Bot is running...")
    bot.infinity_polling()
