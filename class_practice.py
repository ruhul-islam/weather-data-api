import requests


def get_data(url):
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        # print(json.dumps(data, indent=4))
        return data
    else:
        print("Error")
        return None


def parse_json_data(data):
    users_info = []
    for user in data[:3]:
        user_data = {
            'ID': user.get('id'),
            'Name': user.get('name'),
            'Email': user.get('email')
        }
        users_info.append(user_data)

    return users_info


if __name__ == "__main__":
    casper_latitude = 42.8501
    casper_longitude = -106.3252
    open_meteo_url = f"https://api.open-meteo.com/v1/forecast?latitude={casper_latitude}&longitude={casper_longitude}&hourly=temperature_2m,wind_speed_10m"

    weather_data = get_data(open_meteo_url)

    if weather_data:
        print("Data fetched successfully")
        print(weather_data)
    else:
        print("Error")
