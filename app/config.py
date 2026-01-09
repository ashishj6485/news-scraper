from dotenv import load_dotenv
import os

load_dotenv()

MYSQL_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "Ashishjob@123",
    "database": "news_scraper"
}

KEYWORDS = [
    "Python",
    "Cybersecurity",
    "Devops",
    "Startups",
    "Ashish Jaiswal"
]

HEADLESS = False
