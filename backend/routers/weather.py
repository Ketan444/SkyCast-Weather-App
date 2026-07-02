from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database.session import get_db
from models.weather import WeatherHistory
from schemas.weather import WeatherCreate
from services import weather_service
from services.weather_api import get_weather

router = APIRouter()


class FavoritePayload(BaseModel):
    city: str
    favorite: bool


@router.get("/current")
async def get_live_weather(city: str, db: Session = Depends(get_db)):
    """Fetch live weather, save it, and return a rich payload for the dashboard."""
    weather = await get_weather(city)

    if weather is None:
        raise HTTPException(status_code=404, detail=f"City '{city}' not found.")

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
            "feels_like": weather.get("feels_like"),
            "pressure": weather.get("pressure"),
            "visibility": weather.get("visibility"),
            "uv_index": weather.get("uv_index"),
            "cloud_cover": weather.get("cloud_cover"),
        },
    }


@router.get("/history")
def get_history(limit: int = 8, db: Session = Depends(get_db)):
    rows = weather_service.list_all(db, limit=limit)
    return {
        "success": True,
        "data": [
            {
                "id": row.id,
                "city": row.city,
                "temperature": row.temperature,
                "humidity": row.humidity,
                "wind_speed": row.wind_speed,
                "description": row.description,
                "favorite": row.favorite,
                "searched_at": row.searched_at.isoformat(),
            }
            for row in rows
        ],
    }


@router.get("/favorites")
def get_favorites(db: Session = Depends(get_db)):
    rows = weather_service.list_all(db, favorite_only=True, limit=20)
    return {
        "success": True,
        "data": [
            {
                "id": row.id,
                "city": row.city,
                "favorite": row.favorite,
                "searched_at": row.searched_at.isoformat(),
            }
            for row in rows
        ],
    }


@router.post("/favorites/toggle")
def toggle_favorite(payload: FavoritePayload, db: Session = Depends(get_db)):
    row = (
        db.query(WeatherHistory)
        .filter(WeatherHistory.city.ilike(payload.city))
        .order_by(WeatherHistory.searched_at.desc())
        .first()
    )

    if row is None:
        raise HTTPException(status_code=404, detail=f"No weather history found for '{payload.city}'.")

    row.favorite = payload.favorite
    db.commit()
    db.refresh(row)

    return {"success": True, "data": {"city": row.city, "favorite": row.favorite}}
