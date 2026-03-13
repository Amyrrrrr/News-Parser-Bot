import requests
from bs4 import BeautifulSoup
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from config import TELEGRAM_TOKEN


def get_news():
    url = "https://news.ycombinator.com/"
    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    titles = soup.select(".titleline a")

    news_list = []

    for title in titles[:5]:
        text = title.text
        link = title.get("href")
        news_list.append(f"{text}\n{link}")

    return "\n\n".join(news_list)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я бот новостей.\n\nНапиши /news чтобы получить последние новости."
    )


async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    news_text = get_news()
    await update.message.reply_text(news_text)


def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("news", news))

    print("News Bot started")

    app.run_polling()


if __name__ == "__main__":
    main()