import requests
from bs4 import BeautifulSoup
import datetime
from app.scraper.base_scraper import BaseScraper

class GoogleNewsRSSScraper(BaseScraper):
    def search(self):
        self.rss_url = (
            f"https://news.google.com/rss/search?"
            f"q={self.keyword}&hl=en-IN&gl=IN&ceid=IN:en"
        )

    def parse_articles(self):
        response = requests.get(
            self.rss_url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=20
        )

        soup = BeautifulSoup(response.content, "xml")
        articles = []

        for item in soup.find_all("item"):
            articles.append({
                "source": "Google News",
                "title": item.title.text[:500],
                "url": item.link.text,
                "published_at": datetime.datetime.utcnow()
            })

        return articles
