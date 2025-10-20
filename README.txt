Weather Data Project

Description:
Fetches historical weather data for a given location and date using the Open-Meteo API, calculates 5-year averages, and stores results in an SQLite database.

Example context: The event on November 4, 2025 is the Police and Fire Safety Millage Renewal vote in the City of Warren, Michigan. Weather data is collected for that location and date.

Files:
- weather.py: Weather class to fetch and calculate weather data
- database.py: WeatherData table using SQLAlchemy ORM
- main.py: Runs the program, inserts and retrieves weather data
- test.py: Unit tests for get_mean_temp, get_max_wind_speed, and get_sum_precip
- requirements.txt: Required packages

Requirements:
Python 3.10+, openmeteo-requests, requests-cache, retry-requests, SQLAlchemy

How to run:
1. Install dependencies:
   pip install -r requirements.txt
2. Run main program:
   python main.py

Inputs:
- Latitude and longitude (e.g., Warren, MI: 42.4904, -83.013)
- Month, day, year (e.g., November 4, 2025)
- Event context: Police and Fire Safety Millage Renewal vote

Outputs:
- Prints weather data in the console
- Stores data in SQLite database weather_database.db
