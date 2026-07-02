from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.session import Base, engine

from routers import weather
from routers import export
from routers import live_weather
from routers import forecast

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SkyCast Weather API",
    version="2.0.0",
    description="""
    SkyCast Weather API

    Features:
    - Live Weather
    - 5-Day Forecast
    - Weather History CRUD
    - Export to JSON
    - Export to CSV
    - Export to PDF
    """,
)

# ----------------------------
# CORS
# ----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# Health Check
# ----------------------------
@app.get("/", tags=["Health"])
def root():
    return {
        "status": "success",
        "message": "SkyCast Weather API is running 🚀",
        "version": "2.0.0",
    }


# ----------------------------
# Weather CRUD Routes
# ----------------------------
app.include_router(
    weather.router,
    prefix="/weather",
    tags=["Weather CRUD"],
)

# ----------------------------
# Live Weather
# ----------------------------
app.include_router(
    live_weather.router,
    prefix="/live-weather",
    tags=["Live Weather"],
)

# ----------------------------
# 5-Day Forecast
# ----------------------------
app.include_router(
    forecast.router,
    prefix="/forecast",
    tags=["Forecast"],
)

# ----------------------------
# Export Routes
# ----------------------------
app.include_router(
    export.router,
    prefix="/export",
    tags=["Export"],
)