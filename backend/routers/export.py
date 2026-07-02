import csv
import io
import json
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from database.session import get_db
from services import weather_service
from utils.pdf import build_history_pdf

router = APIRouter()


def _rows(db: Session):
    return weather_service.list_all(db, limit=10_000)


@router.get("/json")
def export_json(db: Session = Depends(get_db)):
    rows = [
        {
            "id": r.id, "city": r.city, "latitude": r.latitude, "longitude": r.longitude,
            "temperature": r.temperature, "humidity": r.humidity, "wind_speed": r.wind_speed,
            "description": r.description, "favorite": r.favorite,
            "searched_at": r.searched_at.isoformat(),
        }
        for r in _rows(db)
    ]
    return StreamingResponse(
        iter([json.dumps(rows, indent=2)]),
        media_type="application/json",
        headers={"Content-Disposition": "attachment; filename=weather-history.json"},
    )


@router.get("/csv")
def export_csv(db: Session = Depends(get_db)):
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow([
        "id", "city", "latitude", "longitude", "temperature",
        "humidity", "wind_speed", "description", "favorite", "searched_at",
    ])
    for r in _rows(db):
        writer.writerow([
            r.id, r.city, r.latitude, r.longitude, r.temperature,
            r.humidity, r.wind_speed, r.description, r.favorite, r.searched_at.isoformat(),
        ])
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=weather-history.csv"},
    )


@router.get("/pdf")
def export_pdf(db: Session = Depends(get_db)):
    pdf_bytes = build_history_pdf(_rows(db))
    return StreamingResponse(
        iter([pdf_bytes]),
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=weather-history.pdf"},
    )
