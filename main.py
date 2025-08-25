"""
JobSearch Telegram Bot - GitHub Edition
A multilingual job search bot with admin commands and SQLite database.
"""

import os
import logging
import asyncio
from datetime import datetime
from typing import Dict
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from telegram.constants import ParseMode
import sqlite3

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Environment variables
BOT_TOKEN = os.getenv('BOT_TOKEN')
ADMIN_USER_ID = int(os.getenv('ADMIN_USER_ID', '0'))
DATABASE_URL = os.getenv('DATABASE_URL', 'bot_data.db')

# Initialize SQLite database
def init_database():
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            language TEXT DEFAULT 'en',
            country TEXT,
            profession TEXT,
            notifications_enabled BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

# Translations
TRANSLATIONS = {
    "en": {
        "welcome": "🎉 Welcome to JobSearch Bot!",
        "welcome_desc": "I'll help you find job opportunities worldwide! 🌍\n\nSelect your language:",
        "select_country": "🌍 Great! Now select your country:",
        "enter_profession": "💼 Enter your profession or job title:",
        "searching_jobs": "🔍 Searching for jobs...",
        "job_results": "📊 Found {count} jobs:",
        "help_text": "🤖 **Commands:**\n/start - Start bot\n/help - Show help\n/search - Job search"
    },
    "hi": {
        "welcome": "🎉 JobSearch Bot में आपका स्वागत है!",
        "welcome_desc": "मैं आपको दुनिया भर में नौकरी के अवसर खोजने में मदद करूंगा! 🌍\n\nअपनी भाषा चुनें:",
        "select_country": "🌍 बहुत बढ़िया! अब अपना देश चुनें:",
        "enter_profession": "💼 अपना पेशा या जॉब टाइटल लिखें:",
        "searching_jobs": "🔍 नौकरियां खोजी जा रही हैं...",
        "job_results": "📊 {count} नौकरियां मिलीं:",
        "help_text": "🤖 **कमांड:**\n/start - बॉट शुरू करें\n/help - मदद दिखाएं\n/search - जॉब खोजें"
    }
}

LANGUAGES = [
    {"code": "en", "name": "English", "flag": "🇺🇸"},
    {"code": "hi", "name": "हिन्दी", "flag": "🇮🇳"},
    {"code": "es", "name": "Español", "flag": "🇪🇸"},
    {"code": "fr", "name": "Français", "flag": "🇫🇷"}
]

COUNTRIES = [
    {"name": "United States", "code": "us", "flag": "🇺🇸"},
    {"name": "India", "code": "in", "flag": "🇮🇳"},
    {"name": "United Kingdom", "code": "gb", "flag": "🇬🇧"},
    {"name": "Canada", "code": "ca", "flag": "🇨🇦"},
    {"name": "Germany", "code": "de", "flag": "🇩🇪"},
    {"name": "Australia", "code": "au", "flag": "🇦🇺"}
]

class JobSearchBot:
    def __init__(self):
        self.user_states = {}
        init_database()

    def get_user_language(self, user_id: int) -> str:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute("SELECT language FROM users WHERE user_id = ?", (user_id,))
        result = cursor.fetchone()
        conn.close()
        return result[0] if result else 'en'

    def get_text(self, user_id: int, key: str, **kwargs) -> str:
        lang = self.get_user_language(user_id)
        text = TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)
        return text.format(**kwargs) if kwargs else text

    def save_user_data(self, user_id: int, data: Dict):
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()

        cursor.execute("SELECT user_id FROM users WHERE user_id = ?", (user_id,))
        if cursor.fetchone():
            for key, value in data.items():
                cursor.execute(f"UPDATE users SET {key} = ? WHERE user_id = ?", (value, user_id))
        else:
            cursor.execute("INSERT INTO users (user_id) VALUES (?)", (user_id,))
            for key, value in data.items():
                cursor.execute(f"UPDATE users SET {key} = ? WHERE user_id = ?", (value, user_id))

        conn.commit()
        conn.close()

    def get_mock_jobs(self, query: str, country: str) -> Dict:
        location_map = {
            'in': {'city': 'Mumbai, India', 'currency': '₹', 'multiplier': 100000},
            'us': {'city': 'New York, NY', 'currency': '$', 'multiplier': 1000}
        }

        location = location_map.get(country, location_map['us'])

        return {
            "results": [
                {
                    "id": "1",
                    "title": f"Senior {query} Developer",
                    "company": {"display_name": "TechCorp Inc."},
                    "location": {"display_name": location['city']},
                    "salary_min": 80 * location['multiplier'],
                    "salary_max": 120 * location['multiplier'],
                    "contract_type": "permanent",
                    "applicants_count": 45
                }
            ],
            "count": 1
        }

bot_instance = JobSearchBot()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id

    keyboard = []
    for i in range(0, len(LANGUAGES), 2):
        row = []
        for j in range(i, min(i + 2, len(LANGUAGES))):
            lang = LANGUAGES[j]
            row.append(InlineKeyboardButton(
                f"{lang['flag']} {lang['name']}", 
                callback_data=f"lang_{lang['code']}"
            ))
        keyboard.append(row)

    reply_markup = InlineKeyboardMarkup(keyboard)
    welcome_text = bot_instance.get_text(user_id, 'welcome')
    welcome_desc = bot_instance.get_text(user_id, 'welcome_desc')

    await update.message.reply_text(
        f"{welcome_text}\n\n{welcome_desc}",
        reply_markup=reply_markup,
        parse_mode=ParseMode.MARKDOWN
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    help_text = bot_instance.get_text(user_id, 'help_text')

    if user_id == ADMIN_USER_ID:
        help_text += "\n\n👑 **Admin Commands:**\n/broadcast <msg> - Broadcast message\n/stats - Show statistics"

    await update.message.reply_text(help_text, parse_mode=ParseMode.MARKDOWN)

async def broadcast_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user.id != ADMIN_USER_ID:
        await update.message.reply_text("❌ Access denied.")
        return

    if not context.args:
        await update.message.reply_text("Usage: /broadcast <message>")
        return

    message = ' '.join(context.args)
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users")
    users = cursor.fetchall()
    conn.close()

    count = 0
    for user_row in users:
        try:
            await context.bot.send_message(user_row[0], f"📢 {message}")
            count += 1
        except:
            pass

    await update.message.reply_text(f"✅ Sent to {count} users.")

async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_user.id != ADMIN_USER_ID:
        await update.message.reply_text("❌ Access denied.")
        return

    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]
    conn.close()

    stats_text = f"📊 **Bot Statistics:**\n\n👥 Users: {total_users}\n🤖 Status: Online"
    await update.message.reply_text(stats_text, parse_mode=ParseMode.MARKDOWN)

async def language_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    user_id = update.effective_user.id
    language_code = query.data.split('_')[1]
    bot_instance.save_user_data(user_id, {'language': language_code})

    keyboard = []
    for i in range(0, len(COUNTRIES), 2):
        row = []
        for j in range(i, min(i + 2, len(COUNTRIES))):
            country = COUNTRIES[j]
            row.append(InlineKeyboardButton(
                f"{country['flag']} {country['name']}", 
                callback_data=f"country_{country['code']}"
            ))
        keyboard.append(row)

    reply_markup = InlineKeyboardMarkup(keyboard)
    select_country_text = bot_instance.get_text(user_id, 'select_country')
    await query.edit_message_text(select_country_text, reply_markup=reply_markup)

async def country_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    user_id = update.effective_user.id
    country_code = query.data.split('_')[1]
    bot_instance.save_user_data(user_id, {'country': country_code})
    bot_instance.user_states[user_id] = 'waiting_profession'

    enter_profession_text = bot_instance.get_text(user_id, 'enter_profession')
    await query.edit_message_text(enter_profession_text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    text = update.message.text

    if bot_instance.user_states.get(user_id) == 'waiting_profession':
        searching_text = bot_instance.get_text(user_id, 'searching_jobs')
        await update.message.reply_text(searching_text)

        bot_instance.save_user_data(user_id, {'profession': text})

        # Get user's country for job search
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute("SELECT country FROM users WHERE user_id = ?", (user_id,))
        result = cursor.fetchone()
        conn.close()

        country = result[0] if result else 'us'
        jobs_data = bot_instance.get_mock_jobs(text, country)

        if jobs_data['count'] > 0:
            results_text = bot_instance.get_text(user_id, 'job_results', count=jobs_data['count'])
            await update.message.reply_text(results_text)

            for job in jobs_data['results']:
                currency = "₹" if country == 'in' else "$"
                job_text = f"""**{job['title']}**
🏢 {job['company']['display_name']}
📍 {job['location']['display_name']}
💰 {currency}{job['salary_min']:,} - {currency}{job['salary_max']:,}
👥 {job['applicants_count']} applicants"""

                await update.message.reply_text(job_text, parse_mode=ParseMode.MARKDOWN)

        bot_instance.user_states[user_id] = None

def main() -> None:
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN not set")
        return

    application = Application.builder().token(BOT_TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("broadcast", broadcast_command))
    application.add_handler(CommandHandler("stats", stats_command))
    application.add_handler(CallbackQueryHandler(language_callback, pattern="^lang_"))
    application.add_handler(CallbackQueryHandler(country_callback, pattern="^country_"))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    webhook_url = os.getenv('WEBHOOK_URL')
    if webhook_url:
        # Webhook mode for production
        from flask import Flask, request

        app = Flask(__name__)

        @app.route('/', methods=['POST'])
        def webhook():
            update = Update.de_json(request.get_json(), application.bot)
            asyncio.run(application.process_update(update))
            return 'OK'

        @app.route('/', methods=['GET'])
        def index():
            return "JobSearch Bot is running! 🤖"

        port = int(os.environ.get('PORT', 8080))
        app.run(host='0.0.0.0', port=port)
    else:
        # Polling mode for development
        application.run_polling(drop_pending_updates=True)

if __name__ == '__main__':
    main()
