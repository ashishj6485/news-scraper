from app.services.article_service import scrape_news
from app.config import KEYWORDS, HEADLESS

if __name__ == "__main__":
    for keyword in KEYWORDS:
        scrape_news(keyword, HEADLESS)
