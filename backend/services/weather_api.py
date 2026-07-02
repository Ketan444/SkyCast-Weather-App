import httpx

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


async def get_weather(city: str):
    async with httpx.AsyncClient(timeout=20) as client:

        geo = await client.get(
            GEOCODE_URL,
            params={
                "name": city,
                "count": 1
            }
        )

        geo.raise_for_status()

        geo_data = geo.json()

        if "results" not in geo_data:
            return None

        place = geo_data["results"][0]

        lat = place["latitude"]
        lon = place["longitude"]

        weather = await client.get(
            WEATHER_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
                "timezone": "auto"
            }
        )

        weather.raise_for_status()

        current = weather.json()["current"]

        return {
            "city": place["name"],
            "latitude": lat,
            "longitude": lon,
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "wind_speed": current["wind_speed_10m"],
            "description": "Current Weather"
        }