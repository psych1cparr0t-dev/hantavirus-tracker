import feedparser
from datetime import datetime
import os

RSS_URL = "https://news.google.com/rss/search?q=hantavirus"
OUTPUT_FILE = "daily_news.md"

def fetch_news():
    feed = feedparser.parse(RSS_URL)
    entries = feed.entries[:5]  # Get top 5
    return entries

def update_markdown(entries):
    today_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Check if file exists, if not write header
    if not os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "w") as f:
            f.write("# Daily Hantavirus Tracker\n\n")
            
    with open(OUTPUT_FILE, "a") as f:
        f.write(f"## Update: {today_str}\n")
        if not entries:
            f.write("No news found today.\n\n")
        else:
            for entry in entries:
                title = entry.title
                link = entry.link
                f.write(f"* [{title}]({link})\n")
        f.write("\n---\n\n")

if __name__ == "__main__":
    print("Fetching hantavirus news...")
    news = fetch_news()
    update_markdown(news)
    print("Markdown updated.")
