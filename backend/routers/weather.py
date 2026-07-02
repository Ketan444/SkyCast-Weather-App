from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from schemas.weather import WeatherCreate
from services import weather_service
from services.weather_api import get_weather

router = APIRouter()


@router.get("/current")
async def get_live_weather(city: str, db: Session = Depends(get_db)):
    """
    Fetch live weather from Open-Meteo,
    save it to the database,
    and return the result.
    """

    weather = await get_weather(city)

    if weather is None:
        raise HTTPException(
            status_code=404,
            detail=f"City '{city}' not found."
        )

    weather_data = WeatherCreate(
        city=weather["city"],
        latitude=weather["latitude"],
        longitude=weather["longitude"],
        temperature=weather["temperature"],
        humidity=weather["humidity"],
        wind_speed=weather["wind_speed"],
        description=weather["description"],
        favorite=False,
    )

    saved = weather_service.create(db, weather_data)

    return {
        "success": True,
        "message": "Live weather fetched successfully.",
        "saved_record_id": saved.id,
        "data": {
            "city": saved.city,
            "latitude": saved.latitude,
            "longitude": saved.longitude,
            "temperature": saved.temperature,
            "humidity": saved.humidity,
            "wind_speed": saved.wind_speed,
            "description": saved.description,
            "favorite": saved.favorite,
            "searched_at": saved.searched_at,
        },
    }