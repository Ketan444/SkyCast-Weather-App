import httpx

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing Rime Fog",
    51: "Light Drizzle",
    53: "Moderate Drizzle",
    55: "Dense Drizzle",
    61: "Slight Rain",
    63: "Moderate Rain",
    65: "Heavy Rain",
    71: "Slight Snow",
    73: "Moderate Snow",
    75: "Heavy Snow",
    80: "Rain Showers",
    95: "Thunderstorm",
}


async def get_forecast(city: str):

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

        forecast = await client.get(
            FORECAST_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "daily": ",".join([
                    "weather_code",
                    "temperature_2m_max",
                    "temperature_2m_min",
                    "sunrise",
                    "sunset",
                    "precipitation_probability_max",
                    "wind_speed_10m_max"
                ]),
                "timezone": "auto"
            }
        )

        forecast.raise_for_status()

        daily = forecast.json()["daily"]

        result = []

        for i in range(len(daily["time"])):

            result.append({
                "date": daily["time"][i],
                "weather": WEATHER_CODES.get(
                    daily["weather_code"][i],
                    "Unknown"
                ),
                "max_temperature": daily["temperature_2m_max"][i],
                "min_temperature": daily["temperature_2m_min"][i],
                "rain_probability": daily["precipitation_probability_max"][i],
                "max_wind_speed": daily["wind_speed_10m_max"][i],
                "sunrise": daily["sunrise"][i],
                "sunset": daily["sunset"][i]
            })

        return {
            "city": place["name"],
            "country": place.get("country"),
            "latitude": lat,
            "longitude": lon,
            "forecast": result
        }