import feedparser
import re
import httpx
import asyncio

from fastapi import FastAPI
from cachetools import TTLCache

app = FastAPI(title="News Aggregator API")

# cache news for 5 minutes
news_cache = TTLCache(maxsize=100, ttl=300)

feeds = {
    "aajtak": "https://www.aajtak.in/rssfeeds/?id=home",
    "abp": "https://www.abplive.com/news/world/feed",
    "zee": "https://zeenews.india.com/rss/world-news.xml",
    "ndtv": "https://feeds.feedburner.com/ndtvnews-india-news",
    "indiatv": "https://www.indiatvnews.com/rssnews/topstory.xml",
    "bbc": "https://feeds.bbci.co.uk/hindi/rss.xml"
}


def extract_image(entry):

    if "media_content" in entry:
        return entry.media_content[0]["url"]

    if "media_thumbnail" in entry:
        return entry.media_thumbnail[0]["url"]

    if "links" in entry:
        for link in entry.links:
            if link.get("type", "").startswith("image"):
                return link.href

    if "summary" in entry:
        match = re.search(r'<img.*?src="(.*?)"', entry.summary)
        if match:
            return match.group(1)

    return None


async def fetch_feed(client, source, url):

    try:
        r = await client.get(url, timeout=10)
        feed = feedparser.parse(r.text)

        articles = []

        for entry in feed.entries[:10]:
            articles.append({
                "source": source,
                "title": entry.title,
                "link": entry.link,
                "published": entry.get("published", ""),
                "image": extract_image(entry)
            })

        return articles

    except Exception:
        return []


async def collect_news():

    async with httpx.AsyncClient() as client:

        tasks = [
            fetch_feed(client, source, url)
            for source, url in feeds.items()
        ]

        results = await asyncio.gather(*tasks)

        news = []
        for r in results:
            news.extend(r)

        return news


@app.get("/news")
async def get_news():

    if "news" in news_cache:
        return {"status": "cached", "articles": news_cache["news"]}

    news = await collect_news()

    news_cache["news"] = news

    return {"status": "fresh", "articles": news}


@app.get("/news/{source}")
async def get_source_news(source: str):

    if source not in feeds:
        return {"error": "source not found"}

    async with httpx.AsyncClient() as client:
        articles = await fetch_feed(client, source, feeds[source])

    return {"articles": articles}