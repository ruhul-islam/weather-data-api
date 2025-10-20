import openmeteo_requests
import requests_cache
from retry_requests import retry

# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after=-1)
retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
openmeteo = openmeteo_requests.Client(session=retry_session)


# C1
# Creating a Weather class
class Weather:
    # API base url
    url = "https://archive-api.open-meteo.com/v1/archive"

    def __init__(self, latitude, longitude, month, day, year):
        self.latitude = latitude
        self.longitude = longitude
        self.month = month
        self.day = day
        self.year = year

        # five-year stats
        self.avg_temp = None
        self.min_temp = None
        self.max_temp = None
        self.avg_wind_speed = None
        self.min_wind_speed = None
        self.max_wind_speed = None
        self.sum_precip = None
        self.min_precip = None
        self.max_precip = None

    # c2
    # Helper method to get data for 5 years by calling the API
    def _get_temp_data(self, daily_param):
        values = []

        for i in range(5, 0, -1):
            year = self.year - i
            date = f"{year}-{self.month:02d}-{self.day:02d}"
            params = {
                "latitude": self.latitude,
                "longitude": self.longitude,
                "start_date": date,
                "end_date": date,
                "daily": daily_param,
                "temperature_unit": "fahrenheit",
                "wind_speed_unit": "mph",
                "precipitation_unit": "inch",
            }

            responses = openmeteo.weather_api(self.url, params=params)
            response = responses[0]
            daily = response.Daily()

            # Extract the single value (one variable, one day)
            value = daily.Variables(0).ValuesAsNumpy()[0]
            values.append(float(value))

        return values

    # Method 1: Get temperature data
    def get_mean_temp(self):
        # Get mean temperature for the same date across 5 years
        temps = self._get_temp_data("temperature_2m_mean")

        self.avg_temp = sum(temps) / len(temps)
        self.min_temp = min(temps)
        self.max_temp = max(temps)

    # Method 2: Get wind speed data
    def get_max_wind_speed(self):
        # Get maximum wind speed for the same date across 5 years
        wind_speeds = self._get_temp_data("wind_speed_10m_max")

        self.avg_wind_speed = sum(wind_speeds) / len(wind_speeds)
        self.min_wind_speed = min(wind_speeds)
        self.max_wind_speed = max(wind_speeds)

    # Method 3: Get precipitation data
    def get_sum_precip(self):
        # Get precipitation sum for the same date across 5 years
        precips = self._get_temp_data("precipitation_sum")

        self.sum_precip = sum(precips)
        self.min_precip = min(precips)
        self.max_precip = max(precips)
