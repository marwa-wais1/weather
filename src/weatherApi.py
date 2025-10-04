import requests
import datetime


class WeatherAPI:
    """
    A class to interact with the Visual Crossing Weather API to retrieve weather data.

    Attributes:
    -----------
    endpoint : str
        The base URL for the Visual Crossing Weather API.
    api_key : str
        The API key for accessing the Visual Crossing Weather API.

    Methods:
    --------
    get_daily_weather(location: str, unit_group: str = "metric") -> dict:
        Retrieves daily weather data for the specified location.
        Parameters:
        - location (str): The location for which to get the weather data.
        - unit_group (str): The unit system for the weather data (default is "metric").
        Returns:
        - dict: A dictionary containing the weather data if the request is successful, None otherwise.

    get_hourly_weather(location: str, unit_group: str = "metric") -> dict:
        Retrieves hourly weather data for the specified location.
        Parameters:
        - location (str): The location for which to get the weather data.
        - unit_group (str): The unit system for the weather data (default is "metric").
        Returns:
        - dict: A dictionary containing the weather data if the request is successful, None otherwise.
    """

    def __init__(self, apiKey):
        self.endpoint = "https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline"
        self.api_key = apiKey

    def get_daily_weather(self, location, unit_group="metric"):
        """
        Retrieves daily weather data for the specified location.

        Parameters:
        -----------
        location : str
            The location for which to get the weather data.
        unit_group : str, optional
            The unit system for the weather data (default is "metric").

        Returns:
        --------
        dict
            A dictionary containing the weather data if the request is successful, None otherwise.
        """
        url = f"{self.endpoint}/{location}"
        params = {
            "unitGroup": unit_group,
            "key": self.api_key,
            "contentType": "json",
        }
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            return None

    def get_hourly_weather(self, location, unit_group="metric"):
        """
        Retrieves hourly weather data for the specified location.

        Parameters:
        -----------
        location : str
            The location for which to get the weather data.
        unit_group : str, optional
            The unit system for the weather data (default is "metric").

        Returns:
        --------
        dict
            A dictionary containing the weather data if the request is successful, None otherwise.
        """
        now = datetime.datetime.now()
        date = now.strftime("%Y-%m-%dT%H:%M:%S")
        params = {
            "unitGroup": unit_group,
            "key": self.api_key,
            "contentType": "json",
        }
        url = f"{self.endpoint}/{location}/{date}"
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            return None
