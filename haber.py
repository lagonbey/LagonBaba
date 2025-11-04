import asyncio
import json
import os
from pyrogram import Client
import snscrape.modules.twitter as sntwitter

# === AYARLAR ===
API_ID = 22705097  # kendi Telegram API ID'n (my.telegram.org)
API_HASH = "4bf7d1708683fed77e45a04eb24109db"
BOT_TOKEN = "5524927656:AAHQ576rvZ1nKCqzOt7QgkISBN_AiBs7dd4"
CHANNEL_ID = -1001927430190  # gönderilecek Telegram kanal ID
TWITTER_USERNAME = "gusholderhaber"  # kontrol edilecek Twitter hesabı
STATE_FILE = "last_tweet.json"

app = Client("twitter_to_telegram", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# === SON TWEETİ SAKLAMA ===
def load_last_tweet():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f).get("last_id")
    return None

def save_last_tweet(tweet_id):
    with open(STATE_FILE, "w") as f:
        json.dump({"last_id": tweet_id}, f)

# === YENİ TWEET KONTROL ===
async def check_twitter():
    last_id = load_last_tweet()
    tweets = list(sntwitter.TwitterUserScraper(TWITTER_USERNAME).get_items())
    if not tweets:
        print("Hiç tweet bulunamadı.")
        return

    new_tweets = []
    for tweet in tweets:
        if last_id is None or tweet.id > last_id:
            new_tweets.append(tweet)

    if not new_tweets:
        print("Yeni tweet yok.")
        return

    new_tweets.sort(key=lambda x: x.date)

    for tweet in new_tweets:
        text = tweet.rawContent
        url = f"https://twitter.com/{TWITTER_USERNAME}/status/{tweet.id}"

        # Medya varsa
        media_urls = []
        if tweet.media:
            for media in tweet.media:
                if hasattr(media, "fullUrl"):
                    media_urls.append(media.fullUrl)

        # Telegram'a gönder
        if media_urls:
            for m in media_urls:
                try:
                    await app.send_photo(CHANNEL_ID, photo=m, caption=f"{text}\n\n🔗 {url}")
                except:
                    await app.send_message(CHANNEL_ID, f"{text}\n\n🔗 {url}")
        else:
            await app.send_message(CHANNEL_ID, f"{text}\n\n🔗 {url}")

        save_last_tweet(tweet.id)
        print(f"Gönderildi: {url}")

# === ANA DÖNGÜ ===
async def main():
    print("🤖 Twitter -> Telegram botu çalışıyor...")
    while True:
        try:
            await check_twitter()
        except Exception as e:
            print(f"Hata: {e}")
        await asyncio.sleep(180)  # 3 dakikada bir kontrol

app.start()
asyncio.run(main())
