from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from services.weather_api import get_weather
from schemas.weather import WeatherCreate
from services import weather_service

router = APIRouter()


@router.get("/current")
async def current_weather(city: str, db: Session = Depends(get_db)):
    """
    Fetch current weather from Open-Meteo,
    save it into SQLite,
    and return the weather data.
    """

    weather = await get_weather(city)

    if weather is None:
        raise HTTPException(status_code=404, detail="City not found")

    data = WeatherCreate(
        city=weather["city"],
        latitude=weather["latitude"],
        longitude=weather["longitude"],
        temperature=weather["temperature"],
        humidity=weather["humidity"],
        wind_speed=weather["wind_speed"],
        description=weather["description"],
        favorite=False,
    )

    weather_service.create(db, data)

    return {
        "success": True,
        "message": "Weather fetched successfully",
        "data": weather,
    }