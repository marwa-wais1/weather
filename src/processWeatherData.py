import datetime
import os
from dotenv import load_dotenv
from weatherApi import WeatherAPI


class ProcessWeatherData:
    """Class to process weather data for a given city."""

    def __init__(self, city):
        load_dotenv()
        api_key_visual_crossing = os.getenv("API_KEY_VISUAL_CROSSING")
        self.client = WeatherAPI(api_key_visual_crossing)
        self.daily_weather = self.client.get_daily_weather(city)
        self.hourly_weather = self.client.get_hourly_weather(city)

    def get_hourly(self):
        """Retrieve hourly weather dataq."""
        data = []
        hourly = self.hourly_weather["days"][0]["hours"]
        if hourly:
            for values in hourly:
                dt_object = datetime.datetime.fromtimestamp(
                    values["datetimeEpoch"], datetime.timezone.utc
                )
                hour = dt_object.strftime("%H")
                data_hourly = {"time": hour,
                               "temperature": values["temp"],
                               "feelslike": values["feelslike"],
                               "humidity": values["humidity"],
                               "rain": values["precip"],
                               "rainprob": values["precipprob"],
                               "windspeed": values["windspeed"],
                               "winddir": values["winddir"]
                               }
                data.append(data_hourly)
            return data
        return None

    def get_weekly_weather(self):
        """Retrieve weekly weather data."""
        data_weekly = []
        for i in range(7):
            day = self.daily_weather["days"][i]
            date = datetime.datetime.strptime(day["datetime"], "%Y-%m-%d")
            day_info = {
                "date": day["datetime"],
                "day": date.strftime("%A"),
                "temp": day["temp"],
                "tempmax": day["tempmax"],
                "tempmin": day["tempmin"],
            }
            data_weekly.append(day_info)
        return data_weekly

    def get_description(self):
        """Retrieve weather description."""
        return self.daily_weather.get("description")

    def get_address(self):
        """Retrieve weather address."""
        return self.daily_weather.get("address")

    def get_alerts(self):
        """Retrieve weather alerts."""
        return self.daily_weather.get("alerts")

    def get_date(self):
        """Retrieve date of the weather data."""
        return self.daily_weather["days"][0].get("datetime")

    def get_sunrise(self):
        """Retrieve sunrise time."""
        return self.daily_weather["days"][0].get("sunrise")

    def get_sunset(self):
        """Retrieve sunset time."""
        return self.daily_weather["days"][0].get("sunset")

    def get_temp(self):
        """Retrieve temperature."""
        return self.daily_weather["days"][0].get("temp")

    def get_tempmax(self):
        """Retrieve maximum temperature."""
        return self.daily_weather["days"][0].get("tempmax")

    def get_tempmin(self):
        """Retrieve minimum temperature."""
        return self.daily_weather["days"][0].get("tempmin")

    def get_windgust(self):
        """Retrieve wind gust speed."""
        return self.daily_weather["days"][0].get("windgust")

    def get_uvindex(self):
        """Retrieve UV index."""
        return self.daily_weather["days"][0].get("uvindex")

    def get_feelslike(self):
        """Retrieve feels like temperature."""
        return self.daily_weather["days"][0].get("feelslike")

    def get_humidity(self):
        """Retrieve humidity level."""
        return self.daily_weather["days"][0].get("humidity")

    def get_solar_radiation(self):
        """Retrieve solar radiation."""
        if 'solarradiation' in self.daily_weather['days'][0]:
            return self.daily_weather['days'][0]['solarradiation']
        else:
            return None
    def get_visibility(self):
        """Retrieve visibility."""
        if 'visibility' in self.daily_weather['days'][0]:
            return self.daily_weather['days'][0]['visibility']
        else:
            return None

    def get_precip_prob(self):
        """Retrieve probability of precipitation."""
        if 'precipprob' in self.daily_weather['days'][0]:
            return self.daily_weather['days'][0]['precipprob']
    
    def get_moonphase(self):
        """Retrieve moon phase."""
        if 'moonphase' in self.daily_weather['days'][0]:
            return self.daily_weather['days'][0]['moonphase']
        else:
            return None 


    def get_icon(self):
        """Retrieve weather icon."""
        return self.daily_weather["days"][0].get("icon")
