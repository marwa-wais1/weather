import os
from dotenv import load_dotenv
from newsApi import NewsAPI


class ProcessNews:
    def __init__(self):
        load_dotenv()
        API_KEY_NEWS = os.getenv("API_KEY_newsAPI")
        self.newsApi = NewsAPI(API_KEY_NEWS)
        self.news = self.newsApi.get_top_headlines(country='ch')

    def headlines(self):
        headlines = []
        if self.news['articles']:
            for news in self.news['articles']:
                headlines.append(news['title'])
            return headlines
        else:
            return None
