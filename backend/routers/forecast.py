from fastapi import APIRouter, HTTPException

from services.forecast_api import get_forecast

router = APIRouter()


@router.get("/5-day")
async def five_day_forecast(city: str):

    result = await get_forecast(city)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail=f"City '{city}' not found."
        )

    return {
        "success": True,
        "message": "Forecast fetched successfully",
        "data": result
    }