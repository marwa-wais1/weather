import unittest
from unittest.mock import patch, Mock
from weatherApi import WeatherAPI

class TestWeatherAPI(unittest.TestCase):
    def setUp(self):
        self.api_key = 'test_api_key'
        self.weather_api = WeatherAPI(self.api_key)
    
    @patch('requests.get')
    def test_get_daily_weather_success(self, mock_get):
        # Mock the response
        mock_response = Mock()
        expected_result = {'mock_key': 'mock_value'}
        mock_response.json.return_value = expected_result
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        # Call the method
        location = 'New York'
        result = self.weather_api.get_daily_weather(location)
        
        # Assertions
        self.assertEqual(result, expected_result)
        mock_get.assert_called_once()
        url = f"{self.weather_api.endpoint}/{location}"
        mock_get.assert_called_with(url, params={
            'unitGroup': 'metric',
            'key': self.api_key,
            'contentType': 'json'
        })
    
    @patch('requests.get')
    def test_get_daily_weather_failure(self, mock_get):
        # Mock the response
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        # Call the method
        location = 'New York'
        result = self.weather_api.get_daily_weather(location)
        
        # Assertions
        self.assertIsNone(result)
        mock_get.assert_called_once()
    
    @patch('requests.get')
    def test_get_hourly_weather_success(self, mock_get):
        # Mock the response
        mock_response = Mock()
        expected_result = {'mock_key': 'mock_value'}
        mock_response.json.return_value = expected_result
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        # Call the method
        location = 'New York'
        result = self.weather_api.get_hourly_weather(location)
        
        # Assertions
        self.assertEqual(result, expected_result)
        mock_get.assert_called_once()
    
    @patch('requests.get')
    def test_get_hourly_weather_failure(self, mock_get):
        # Mock the response
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        # Call the method
        location = 'New York'
        result = self.weather_api.get_hourly_weather(location)
        
        # Assertions
        self.assertIsNone(result)
        mock_get.assert_called_once()

if __name__ == '__main__':
    unittest.main()
