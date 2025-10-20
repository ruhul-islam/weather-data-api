from database import WeatherData, session
from weather import Weather


def main():
    # The event will take place on Nov 4th, 2025 in Warren, Michigan
    latitude = 42.4904
    longitude = -83.013
    month = 11
    day = 4
    year = 2025

    # Create an instance of weather class
    my_weather = Weather(latitude, longitude, month, day, year)

    # Call methods to populate the data
    my_weather.get_mean_temp()
    my_weather.get_max_wind_speed()
    my_weather.get_sum_precip()

    # Clear existing data from the table (for testing purposes)
    session.query(WeatherData).delete()
    session.commit()
    print("Previous data cleared from database")

    # Populate the database table with weather data
    weather_record = WeatherData(
        latitude=my_weather.latitude,
        longitude=my_weather.longitude,
        month=my_weather.month,
        day=my_weather.day,
        year=my_weather.year,
        avg_temp=my_weather.avg_temp,
        max_temp=my_weather.max_temp,
        min_temp=my_weather.min_temp,
        avg_wind_speed=my_weather.avg_wind_speed,
        max_wind_speed=my_weather.max_wind_speed,
        min_wind_speed=my_weather.min_wind_speed,
        sum_precip=my_weather.sum_precip,
        max_precip=my_weather.max_precip,
        min_precip=my_weather.min_precip
    )

    # Add and commit
    session.add(weather_record)
    session.commit()
    print("Weather data inserted successfully!")

    # C6: Query and display stored data
    result = session.query(WeatherData).where(WeatherData.id == 1).first()

    if result:
        print(f"Location: ({result.latitude}, {result.longitude}) on {result.month}/{result.day}/{result.year}")
        print(f"  Avg Temp: {result.avg_temp:.2f} °F")
        print(f"  Min Temp: {result.min_temp:.2f} °F")
        print(f"  Max Temp: {result.max_temp:.2f} °F")
        print(f"  Avg Wind Speed: {result.avg_wind_speed:.2f} mph")
        print(f"  Min Wind Speed: {result.min_wind_speed:.2f} mph")
        print(f"  Max Wind Speed: {result.max_wind_speed:.2f} mph")
        print(f"  Total Precipitation: {result.sum_precip:.2f} in")
        print(f"  Min Precipitation: {result.min_precip:.2f} in")
        print(f"  Max Precipitation: {result.max_precip:.2f} in")
    else:
        print("No data found in database.")


if __name__ == "__main__":
    main()
