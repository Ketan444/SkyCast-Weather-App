from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime

from database.session import Base


class WeatherHistory(Base):
    __tablename__ = "weather_history"

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String(120), nullable=False, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    temperature = Column(Float, nullable=False)
    humidity = Column(Float, nullable=False)
    wind_speed = Column(Float, nullable=False)
    description = Column(String(200), nullable=False)
    searched_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    favorite = Column(Boolean, default=False, nullable=False)
