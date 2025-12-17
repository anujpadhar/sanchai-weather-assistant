import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_weather(city: str) -> str:
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        return "Weather API key is not configured."

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url)

    if response.status_code != 200:
        return "Sorry, I couldn't find the weather for that city."

    data = response.json()
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"It’s {temp}°C with {desc} in {city}."
