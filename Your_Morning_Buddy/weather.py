import requests
from google import genai
from dotenv import load_dotenv

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Foggy",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def Weather_fetcher(city):
    # 1. Geocoding API: get latitude & longitude for the city
    geo_response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1},
        timeout=15,
    )
    geo_response.raise_for_status()
    results = geo_response.json().get("results")
    if not results:
        raise ValueError(f"City '{city}' not found.")

    place = results[0]
    lat = place["latitude"]
    lon = place["longitude"]

    # 2. Forecast API: fetch current weather
    weather_response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "current": (
                "temperature_2m,relative_humidity_2m,"
                "apparent_temperature,weather_code,wind_speed_10m"
            ),
            "timezone": "auto",
        },
        timeout=15,
    )
    weather_response.raise_for_status()
    current = weather_response.json()["current"]
    code = current.get("weather_code", -1)

    return {
        "city": place["name"],
        "country": place.get("country", ""),
        "latitude": lat,
        "longitude": lon,
        "temperature_c": current["temperature_2m"],
        "feels_like_c": current["apparent_temperature"],
        "humidity_pct": current["relative_humidity_2m"],
        "wind_speed_kmh": current["wind_speed_10m"],
        "condition": WEATHER_CODES.get(code, f"Weather code {code}"),
        "time": current["time"],
    }

load_dotenv()
client = genai.Client()


def Get_weather(city):
    weather = Weather_fetcher(city)
    prompt = (
        f"Give a morning weather update and one practical tip "
        f"for {weather['city']}, {weather['country']} based on this data: {weather}"
    )
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    return interaction.output_text
