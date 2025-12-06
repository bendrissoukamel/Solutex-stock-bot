import telebot
import pandas as pd
import os

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

inventory_file = "inventory.csv"
inventory = pd.read_csv(inventory_file)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, 
    "👋 مرحبا بك في Bot المخزون الخاص بـ SOLUTEX.\n"
    "🔍 أرسل *الكود* أو *اسم المنتج* أو *اللون* وسيتم البحث مباشرة.",
    parse_mode="Markdown")

@bot.message_handler(func=lambda message: True)
def search_product(msg):
    query = msg.text.lower().strip()

    results = inventory[
        inventory['code'].str.lower().str.contains(query) |
        inventory['designation'].str.lower().str.contains(query) |
        inventory['couleur'].str.lower().str.contains(query)
    ]

    if results.empty:
        bot.reply_to(msg, "❌ لم يتم العثور على المنتج. حاول بكلمة أخرى.")
        return

    for index, row in results.iterrows():

        text = (
            f"📦 **المنتج:** {row['designation']}\n"
            f"🎨 **اللون/الموديل:** {row['couleur']}\n"
            f"🔢 **الكود:** {row['code']}\n"
            f"📊 **الكمية:** {row['quantity']}\n"
            f"💰 **السعر:** {row['price']} دج"
        )

        if pd.notna(row['image_url']):
            bot.send_photo(msg.chat.id, row['image_url'], caption=text, parse_mode="Markdown")
        else:
            bot.send_message(msg.chat.id, text, parse_mode="Markdown")

bot.infinity_polling()
