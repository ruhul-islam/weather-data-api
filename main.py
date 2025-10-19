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


if __name__ == "__main__":
    main()
