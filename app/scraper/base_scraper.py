from abc import ABC, abstractmethod

class BaseScraper(ABC):
    def __init__(self, page, keyword):
        self.page = page
        self.keyword = keyword

    @abstractmethod
    def search(self):
        pass

    @abstractmethod
    def parse_articles(self):
        pass
