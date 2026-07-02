from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class WeatherBase(BaseModel):
    city: str = Field(..., min_length=1, max_length=120)
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    temperature: float
    humidity: float = Field(..., ge=0, le=100)
    wind_speed: float = Field(..., ge=0)
    description: str = Field(..., min_length=1, max_length=200)


class WeatherCreate(WeatherBase):
    favorite: bool = False


class WeatherUpdate(BaseModel):
    city: Optional[str] = Field(None, min_length=1, max_length=120)
    temperature: Optional[float] = None
    humidity: Optional[float] = Field(None, ge=0, le=100)
    wind_speed: Optional[float] = Field(None, ge=0)
    description: Optional[str] = Field(None, min_length=1, max_length=200)
    favorite: Optional[bool] = None


class WeatherOut(WeatherBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    favorite: bool
    searched_at: datetime
