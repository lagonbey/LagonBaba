"""
Basit Twitter scraper - snscrape kütüphanesi kullanarak
"""
import subprocess
import json

def fetch_with_snscrape(username, count=1):
    """
    snscrape kullanarak tweet çeker (kurulum gerektirir: pip install snscrape)
    """
    try:
        # snscrape komutunu çalıştır
        cmd = f'snscrape --jsonl --max-results {count} twitter-user {username}'
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0 and result.stdout:
            # İlk satırı al (en son tweet)
            lines = result.stdout.strip().split('\n')
            if lines:
                tweet_data = json.loads(lines[0])
                return {
                    'username': username,
                    'text': tweet_data.get('content', 'N/A'),
                    'date': tweet_data.get('date', 'N/A'),
                    'url': tweet_data.get('url', 'N/A'),
                    'likes': tweet_data.get('likeCount', 0),
                    'retweets': tweet_data.get('retweetCount', 0)
                }
        
        return None
    except Exception as e:
        print(f"snscrape hatası: {e}")
        return None

def display_tweet(tweet_data):
    """
    Tweet verisini ekrana yazdırır
    """
    if not tweet_data:
        print("❌ Tweet bulunamadı!")
        return
    
    print("\n" + "="*60)
    print(f"🐦 @{tweet_data['username']} - Son Post")
    print("="*60)
    print(f"\n📝 İçerik:")
    print(f"{tweet_data['text']}")
    print(f"\n📅 Tarih: {tweet_data['date']}")
    print(f"🔗 URL: {tweet_data.get('url', 'N/A')}")
    
    if 'likes' in tweet_data:
        print(f"❤️  Beğeni: {tweet_data['likes']}")
    if 'retweets' in tweet_data:
        print(f"🔄 Retweet: {tweet_data['retweets']}")
    
    print("="*60 + "\n")

def main():
    username = "gusholderhaber"
    
    print(f"🔍 @{username} kullanıcısının son postu getiriliyor...\n")
    print("📦 Not: Bu script snscrape kütüphanesini kullanır.")
    print("   Kurulum: pip install snscrape\n")
    
    tweet = fetch_with_snscrape(username)
    
    if tweet:
        display_tweet(tweet)
    else:
        print("❌ Tweet çekilemedi.")
        print("\n💡 Çözüm önerileri:")
        print("   1. snscrape kurulu mu kontrol edin: pip install snscrape")
        print("   2. İnternet bağlantınızı kontrol edin")
        print("   3. Kullanıcı adının doğru olduğundan emin olun")

if __name__ == "__main__":
    main()
