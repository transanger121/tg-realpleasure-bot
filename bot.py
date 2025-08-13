import feedparser, telegram, time, os

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
RSS_URL = "https://www.redgifs.com/browse/trans.rss"

bot = telegram.Bot(token=BOT_TOKEN)

while True:
    feed = feedparser.parse(RSS_URL)
    for entry in feed.entries[:5]:
        try:
            bot.send_video(chat_id=CHANNEL_ID,
                           video=entry.media_content[0]["url"],
                           caption=entry.title[:60])
            time.sleep(1)
        except Exception as e:
            print(e)
    time.sleep(24*60*60)