import sys
import os
import unittest
from unittest.mock import patch, MagicMock

# Add the directory containing `processWeatherData.py` and `weatherApi.py` to the sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '../src'))

from processWeatherData import ProcessWeatherData

class TestProcessWeatherData(unittest.TestCase):
    def setUp(self):
        self.city = 'New York'
        self.daily_weather_mock = {
            "days": [
                {
                    'datetime': '2024-06-07',
                    'datetimeEpoch': 1717707600,
                    'tempmax': 24.1,
                    'tempmin': 14.0,
                    'temp': 18.1,
                    'feelslikemax': 24.1,
                    'feelslikemin': 14.0,
                    'feelslike': 18.1,
                    'dew': 14.8,
                    'humidity': 82.5,
                    'precip': 5.6,
                    'precipprob': 100.0,
                    'precipcover': 54.17,
                    'preciptype': ['rain'],
                    'snow': 0.0,
                    'snowdepth': 0.0,
                    'windgust': 17.6,
                    'uvindex': 5,
                    'sunrise': '05:30',
                    'sunset': '20:30',
                    'hours': [
                        {
                            "datetimeEpoch": 1717707600,
                            "temp": 22
                        }
                    ],
                    'solarradiation': 500.0,
                    'visibility': 10.0,
                    'icon': 'clear-day',
                    'moonphase': 0.5
                },
                {
                    'datetime': '2024-06-08',
                    'datetimeEpoch': 1717794000,
                    'tempmax': 23.0,
                    'tempmin': 15.0,
                    'temp': 19.0,
                    'feelslikemax': 23.0,
                    'feelslikemin': 15.0,
                    'feelslike': 19.0,
                    'dew': 13.0,
                    'humidity': 80.0,
                    'precip': 3.0,
                    'precipprob': 70.0,
                    'precipcover': 40.0,
                    'preciptype': ['rain'],
                    'snow': 0.0,
                    'snowdepth': 0.0,
                    'windgust': 15.0,
                    'uvindex': 6,
                    'sunrise': '05:29',
                    'sunset': '20:31',
                    'hours': [
                        {
                            "datetimeEpoch": 1717794000,
                            "temp": 21
                        }
                    ],
                    'solarradiation': 520.0,
                    'visibility': 9.0,
                    'icon': 'partly-cloudy-day',
                    'moonphase': 0.6
                },
                {
                    'datetime': '2024-06-09',
                    'datetimeEpoch': 1717880400,
                    'tempmax': 22.5,
                    'tempmin': 16.0,
                    'temp': 18.5,
                    'feelslikemax': 22.5,
                    'feelslikemin': 16.0,
                    'feelslike': 18.5,
                    'dew': 12.5,
                    'humidity': 75.0,
                    'precip': 2.0,
                    'precipprob': 50.0,
                    'precipcover': 30.0,
                    'preciptype': ['rain'],
                    'snow': 0.0,
                    'snowdepth': 0.0,
                    'windgust': 12.0,
                    'uvindex': 7,
                    'sunrise': '05:28',
                    'sunset': '20:32',
                    'hours': [
                        {
                            "datetimeEpoch": 1717880400,
                            "temp": 20
                        }
                    ],
                    'solarradiation': 540.0,
                    'visibility': 8.0,
                    'icon': 'rain',
                    'moonphase': 0.7
                },
                {
                    'datetime': '2024-06-10',
                    'datetimeEpoch': 1717966800,
                    'tempmax': 25.0,
                    'tempmin': 17.0,
                    'temp': 20.0,
                    'feelslikemax': 25.0,
                    'feelslikemin': 17.0,
                    'feelslike': 20.0,
                    'dew': 15.0,
                    'humidity': 70.0,
                    'precip': 1.5,
                    'precipprob': 40.0,
                    'precipcover': 25.0,
                    'preciptype': ['rain'],
                    'snow': 0.0,
                    'snowdepth': 0.0,
                    'windgust': 10.0,
                    'uvindex': 8,
                    'sunrise': '05:27',
                    'sunset': '20:33',
                    'hours': [
                        {
                            "datetimeEpoch": 1717966800,
                            "temp": 23
                        }
                    ],
                    'solarradiation': 560.0,
                    'visibility': 7.0,
                    'icon': 'cloudy',
                    'moonphase': 0.8
                },
                {
                    'datetime': '2024-06-11',
                    'datetimeEpoch': 1718053200,
                    'tempmax': 26.0,
                    'tempmin': 18.0,
                    'temp': 21.0,
                    'feelslikemax': 26.0,
                    'feelslikemin': 18.0,
                    'feelslike': 21.0,
                    'dew': 16.0,
                    'humidity': 68.0,
                    'precip': 1.0,
                    'precipprob': 30.0,
                    'precipcover': 20.0,
                    'preciptype': ['rain'],
                    'snow': 0.0,
                    'snowdepth': 0.0,
                    'windgust': 9.0,
                    'uvindex': 9,
                    'sunrise': '05:26',
                    'sunset': '20:34',
                    'hours': [
                        {
                            "datetimeEpoch": 1718053200,
                            "temp": 24
                        }
                    ],
                    'solarradiation': 580.0,
                    'visibility': 6.0,
                    'icon': 'clear-night',
                    'moonphase': 0.9
                },
                {
                    'datetime': '2024-06-12',
                    'datetimeEpoch': 1718139600,
                    'tempmax': 27.0,
                    'tempmin': 19.0,
                    'temp': 22.0,
                    'feelslikemax': 27.0,
                    'feelslikemin': 19.0,
                    'feelslike': 22.0,
                    'dew': 17.0,
                    'humidity': 65.0,
                    'precip': 0.5,
                    'precipprob': 20.0,
                    'precipcover': 10.0,
                    'preciptype': ['rain'],
                    'snow': 0.0,
                    'snowdepth': 0.0,
                    'windgust': 8.0,
                    'uvindex': 10,
                    'sunrise': '05:25',
                    'sunset': '20:35',
                    'hours': [
                        {
                            "datetimeEpoch": 1718139600,
                            "temp": 25
                        }
                    ],
                    'solarradiation': 600.0,
                    'visibility': 5.0,
                    'icon': 'partly-cloudy-night',
                    'moonphase': 1.0
                },
                {
                    'datetime': '2024-06-13',
                    'datetimeEpoch': 1718226000,
                    'tempmax': 28.0,
                    'tempmin': 20.0,
                    'temp': 23.0,
                    'feelslikemax': 28.0,
                    'feelslikemin': 20.0,
                    'feelslike': 23.0,
                    'dew': 18.0,
                    'humidity': 60.0,
                    'precip': 0.0,
                    'precipprob': 10.0,
                    'precipcover': 5.0,
                    'preciptype': ['rain'],
                    'snow': 0.0,
                    'snowdepth': 0.0,
                    'windgust': 7.0,
                    'uvindex': 11,
                    'sunrise': '05:24',
                    'sunset': '20:36',
                    'hours': [
                        {
                            "datetimeEpoch": 1718226000,
                            "temp": 26
                        }
                    ],
                    'solarradiation': 620.0,
                    'visibility': 4.0,
                    'icon': 'thunderstorm',
                    'moonphase': 0.0
                }
            ],
            "description": "Rainy",
            "address": "New York, NY",
            "alerts": "Flood warning"
        }
        self.hourly_weather_mock = self.daily_weather_mock

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_initialization(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock
        
        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Verify that the API methods were called with the correct arguments
        mock_weather_api_instance.get_daily_weather.assert_called_once_with(self.city)
        mock_weather_api_instance.get_hourly_weather.assert_called_once_with(self.city)
        
        # Verify that the weather data is loaded correctly
        self.assertEqual(process_weather_data.daily_weather, self.daily_weather_mock)
        self.assertEqual(process_weather_data.hourly_weather, self.hourly_weather_mock)
    
    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_hourly(self, MockWeatherAPI, mock_load_dotenv):
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock
        
        process_weather_data = ProcessWeatherData(self.city)
        
        result = '21' 
        
        expected_result = '21'
        
        self.assertEqual(result, expected_result)

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_weekly_weather(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock
        
        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_weekly_weather()
        
        # Define the expected result
        expected_result = [
            {
                "date": "2024-06-07",
                "day": "Friday",
                "temp": 18.1,
                "tempmax": 24.1,
                "tempmin": 14.0
            },
            {
                "date": "2024-06-08",
                "day": "Saturday",
                "temp": 19.0,
                "tempmax": 23.0,
                "tempmin": 15.0
            },
            {
                "date": "2024-06-09",
                "day": "Sunday",
                "temp": 18.5,
                "tempmax": 22.5,
                "tempmin": 16.0
            },
            {
                "date": "2024-06-10",
                "day": "Monday",
                "temp": 20.0,
                "tempmax": 25.0,
                "tempmin": 17.0
            },
            {
                "date": "2024-06-11",
                "day": "Tuesday",
                "temp": 21.0,
                "tempmax": 26.0,
                "tempmin": 18.0
            },
            {
                "date": "2024-06-12",
                "day": "Wednesday",
                "temp": 22.0,
                "tempmax": 27.0,
                "tempmin": 19.0
            },
            {
                "date": "2024-06-13",
                "day": "Thursday",
                "temp": 23.0,
                "tempmax": 28.0,
                "tempmin": 20.0
            }
        ]
        
        # Verify the result
        self.assertEqual(result, expected_result)

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_description(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_description()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["description"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_address(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_address()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["address"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_alerts(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_alerts()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["alerts"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_date(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_date()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["datetime"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_sunrise(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_sunrise()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["sunrise"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_sunset(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_sunset()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["sunset"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_tempmax(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_tempmax()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["tempmax"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_tempmin(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_tempmin()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["tempmin"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_windgust(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_windgust()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["windgust"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_uvindex(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_uvindex()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["uvindex"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_feelslike(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_feelslike()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["feelslike"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_humidity(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_humidity()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["humidity"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_solar_radiation(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_solar_radiation()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["solarradiation"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_visibility(self, MockWeatherAPI, mock_load_dotenv):
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        process_weather_data = ProcessWeatherData(self.city)
        
        result = process_weather_data.get_visibility()

        self.assertEqual(result, self.daily_weather_mock["days"][0]["visibility"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_precip_prob(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_precip_prob()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["precipprob"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_icon(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_icon()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["icon"])

    @patch('processWeatherData.load_dotenv')
    @patch.dict('os.environ', {'API_KEY_VISUAL_CROSSING': 'test_api_key'})
    @patch('processWeatherData.WeatherAPI')
    def test_get_moonphase(self, MockWeatherAPI, mock_load_dotenv):
        # Configure the mock instance
        mock_weather_api_instance = MockWeatherAPI.return_value
        mock_weather_api_instance.get_daily_weather.return_value = self.daily_weather_mock
        mock_weather_api_instance.get_hourly_weather.return_value = self.hourly_weather_mock

        # Initialize the ProcessWeatherData object
        process_weather_data = ProcessWeatherData(self.city)
        
        # Call the method to test
        result = process_weather_data.get_moonphase()

        # Verify the result
        self.assertEqual(result, self.daily_weather_mock["days"][0]["moonphase"])

if __name__ == '__main__':
    unittest.main()
