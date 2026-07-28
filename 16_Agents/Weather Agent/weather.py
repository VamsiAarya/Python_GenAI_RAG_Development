import requests
from dotenv import load_dotenv
import os

load_dotenv()


def build_weather_context(weather_data: dict) -> dict:
    location = weather_data["location"]
    current = weather_data["current"]

    return {
        "location": {
            "city": location["name"],
            "region": location["region"],
            "country": location["country"],
            "local_time": location["localtime"]
        },
        "weather": {
            "condition": current["condition"]["text"],
            "is_day": bool(current["is_day"]),

            "temperature": {
                "celsius": current["temp_c"],
                "fahrenheit": current["temp_f"],
                "feels_like_celsius": current["feelslike_c"],
                "feels_like_fahrenheit": current["feelslike_f"]
            },

            "wind": {
                "speed_kph": current["wind_kph"],
                "speed_mph": current["wind_mph"],
                "direction": current["wind_dir"]
            },

            "atmosphere": {
                "humidity": current["humidity"],
                "cloud_cover": current["cloud"],
                "uv_index": current["uv"]
            },

            "precipitation": {
                "chance_of_rain": current["chance_of_rain"],
                "chance_of_snow": current["chance_of_snow"]
            }
        }
    }


def get_todays_weather(city: str):

    endpoint = (
        f"{os.getenv('weather_app_base_url')}/current.json?q={city}&key={os.getenv('weather_app_api_key')}"
    )

    response = requests.get(endpoint)
    response.raise_for_status()      # Raises an exception if the API call fails

    weather_data = response.json()

    weather_context = build_weather_context(weather_data)

    return weather_context
