import sys
import os
import unittest
from unittest.mock import patch


sys.path.append(os.path.join(os.path.dirname(__file__), '../src'))

from processNewsData import ProcessNews

class TestProcessNews(unittest.TestCase):
    @patch('processNewsData.load_dotenv')
    @patch('processNewsData.NewsAPI')
    @patch.dict('os.environ', {'API_KEY_newsAPI': 'test_api_key'})
    def test_headlines_with_articles(self, MockNewsAPI, mock_load_dotenv):
        # Mock the response from NewsAPI
        mock_news_api_instance = MockNewsAPI.return_value
        mock_news_api_instance.get_top_headlines.return_value = {
            'articles': [
                {
                    'title': 'Test Title 1',
                    'url': 'http://testurl1.com',
                    'urlToImage': 'http://testurl1.com/image.jpg'
                },
                {
                    'title': 'Test Title 2',
                    'url': 'http://testurl2.com',
                    'urlToImage': 'http://testurl2.com/image.jpg'
                }
            ]
        }

        process_news = ProcessNews()
        headlines = process_news.headlines()

        expected_headlines = ['Test Title 1', 'Test Title 2']

        self.assertEqual(headlines, expected_headlines)

    @patch('processNewsData.load_dotenv')
    @patch('processNewsData.NewsAPI')
    @patch.dict('os.environ', {'API_KEY_newsAPI': 'test_api_key'})
    def test_headlines_with_no_articles(self, MockNewsAPI, mock_load_dotenv):
        # Mock the response from NewsAPI
        mock_news_api_instance = MockNewsAPI.return_value
        mock_news_api_instance.get_top_headlines.return_value = {
            'articles': []
        }

        process_news = ProcessNews()
        headlines = process_news.headlines()

        self.assertIsNone(headlines)

if __name__ == '__main__':
    unittest.main()
