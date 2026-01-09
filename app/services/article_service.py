from app.scraper.sites.google_news_rss import GoogleNewsRSSScraper
from app.database.models import save_article

def scrape_news(keyword, headless=None):
    scraper = GoogleNewsRSSScraper(None, keyword)
    scraper.search()
    articles = scraper.parse_articles()

    print(f"Keyword='{keyword}', Found={len(articles)}")

    for article in articles:
        save_article(article, keyword)
