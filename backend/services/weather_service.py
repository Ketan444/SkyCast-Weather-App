from typing import Optional
from sqlalchemy.orm import Session

from models.weather import WeatherHistory
from schemas.weather import WeatherCreate, WeatherUpdate


def create(db: Session, data: WeatherCreate) -> WeatherHistory:
    obj = WeatherHistory(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def list_all(db: Session, favorite_only: bool = False, limit: int = 100) -> list[WeatherHistory]:
    q = db.query(WeatherHistory)
    if favorite_only:
        q = q.filter(WeatherHistory.favorite.is_(True))
    return q.order_by(WeatherHistory.searched_at.desc()).limit(limit).all()


def get(db: Session, entry_id: int) -> Optional[WeatherHistory]:
    return db.query(WeatherHistory).filter(WeatherHistory.id == entry_id).first()


def update(db: Session, entry_id: int, data: WeatherUpdate) -> Optional[WeatherHistory]:
    obj = get(db, entry_id)
    if not obj:
        return None
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


def delete(db: Session, entry_id: int) -> bool:
    obj = get(db, entry_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
