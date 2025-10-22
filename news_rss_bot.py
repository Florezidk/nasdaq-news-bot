import time
import logging
import requests
import feedparser

# 🔧 CONFIGURACIÓN
BOT_TOKEN = "8412750514:AAG68NmzbvcbkL2wneCjnYv0il5GX7BFrDc"
CHAT_ID = "8103624788"

# 📰 FUENTES RSS FINANCIERAS
RSS_FEEDS = [
    # NASDAQ
    "https://www.nasdaq.com/feed/rssoutbound",
    "https://www.nasdaq.com/feed/rsscompanynews",
    "https://www.nasdaq.com/feed/rssmarketactivity",

    # CNBC
    "https://www.cnbc.com/id/100003114/device/rss/rss.html",  # Business
    "https://www.cnbc.com/id/10001147/device/rss/rss.html",   # Top News
    "https://www.cnbc.com/id/15839135/device/rss/rss.html",   # Technology

    # Reuters
    "https://feeds.reuters.com/reuters/businessNews",
    "https://feeds.reuters.com/reuters/technologyNews",
    "https://feeds.reuters.com/reuters/worldNews",
    "https://feeds.reuters.com/reuters/marketsNews",

    # Bloomberg
    "https://feeds.bloomberg.com/markets/news.rss",
    "https://feeds.bloomberg.com/technology/news.rss",

    # Yahoo Finance
    "https://finance.yahoo.com/news/rssindex",
    "https://feeds.finance.yahoo.com/rss/2.0/headline?s=^IXIC",

    # MarketWatch
    "https://feeds.marketwatch.com/marketwatch/topstories/",
    "https://feeds.marketwatch.com/marketwatch/marketpulse/",
    "https://feeds.marketwatch.com/marketwatch/realtimeheadlines/",
    
    # Investing.com
    "https://www.investing.com/rss/news_25.rss",
    "https://www.investing.com/rss/news_285.rss",
    "https://www.investing.com/rss/news_95.rss"
]

# Cada cuántos segundos revisa las fuentes
POLL_INTERVAL = 20  # puedes subirlo a 120 o bajarlo a 30 si quieres más frecuencia
E
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")E

def send_telegram_message(text):
    """Envía un mensaje al chat de Telegram"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text, "parse_mode": "Markdown"}
    try:
        requests.post(url, data=payload, timeout=10)
    except Exception as e:
        logging.error(f"Error al enviar mensaje: {e}")

def check_feeds():
    """Lee las fuentes RSS y envía los últimos titulares"""
    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            if not feed.entries:
                continue
            logging.info(f"Revisando feed: {feed_url}")
            for entry in feed.entries[:2]:  # solo los 2 más recientes por fuente
                title = entry.title
                link = entry.link
                message = f"📰 *{title}*\n{link}"
                send_telegram_message(message)
                time.sleep(1)
        except Exception as e:
            logging.error(f"Error leyendo feed {feed_url}: {e}")

if __name__ == "__main__":
    logging.info(f"Iniciando bot de noticias (intervalo {POLL_INTERVAL}s)")
    while True:
        check_feeds()
        time.sleep(POLL_INTERVAL)
