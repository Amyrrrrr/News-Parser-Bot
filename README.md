# Telegram News Parser Bot

This project is a Telegram bot that fetches and sends the latest news from Hacker News.

The bot uses web scraping to collect news titles and links and sends them directly in Telegram.

Features:

- Telegram bot interface
- Web scraping with BeautifulSoup
- Fetches latest news articles
- Simple command interface

Technologies:

- Python
- python-telegram-bot
- requests
- BeautifulSoup

Commands:

/start - start the bot  
/news - get the latest news

Installation:

pip install -r requirements.txt

Create config.py and add your bot token:

TELEGRAM_TOKEN = "YOUR_TELEGRAM_TOKEN"

Run the bot:

python bot.py