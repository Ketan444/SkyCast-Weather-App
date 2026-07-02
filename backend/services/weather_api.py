import httpx

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mostly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Rain showers",
    95: "Thunderstorm",
}


async def get_weather(city: str):
    async with httpx.AsyncClient(timeout=20) as client:
        geo = await client.get(GEOCODE_URL, params={"name": city, "count": 1})
        geo.raise_for_status()

        geo_data = geo.json()
        if "results" not in geo_data or not geo_data["results"]:
            return None

        place = geo_data["results"][0]
        lat = place["latitude"]
        lon = place["longitude"]

        weather = await client.get(
            WEATHER_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,pressure_msl,visibility,cloud_cover,weather_code,uv_index",
                "timezone": "auto",
            },
        )
        weather.raise_for_status()

        current = weather.json()["current"]
        code = current.get("weather_code")

        return {
            "city": place["name"],
            "country": place.get("country"),
            "latitude": lat,
            "longitude": lon,
            "temperature": current["temperature_2m"],
            "feels_like": current.get("apparent_temperature"),
            "humidity": current["relative_humidity_2m"],
            "wind_speed": current["wind_speed_10m"],
            "pressure": current.get("pressure_msl"),
            "visibility": current.get("visibility"),
            "cloud_cover": current.get("cloud_cover"),
            "uv_index": current.get("uv_index"),
            "description": WEATHER_CODES.get(code, "Current Weather"),
        }