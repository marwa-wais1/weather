import requests


class NewsAPI():

    def __init__(self, apikey):
        self.apikey = apikey
        self.endpoint = 'https://newsapi.org/v2/'
        self.top_headlines = 'top-headlines'

    def get_top_headlines(
            self,
            q=None,
            sources=None,
            category=None,
            country=None,
            sort_by=None):
        url = self.endpoint + self.top_headlines + '?apiKey=' + self.apikey

        if q:
            url += '&q=' + q
        if sources:
            url += '&sources=' + sources
        if category:
            url += '&category=' + category
        if country:
            url += '&country=' + country
        if sort_by:
            url += '&sort_by=' + sort_by

        response = requests.get(url)
        return response.json()
