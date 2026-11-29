
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

from settings_engine import generate_settings
from device_database import get_brands, get_models

app = FastAPI(
    title="Gaming Settings AI",
    description="PUBG Mobile and Free Fire Settings Platform",
    version="1.2.0"
)


class SettingsRequest(BaseModel):
    game: str
    brand: Optional[str] = None
    phone_model: str


@app.get("/")
def home():
    return {
        "status": "online",
        "project": "Gaming Settings AI",
        "games": ["PUBG Mobile", "Free Fire"]
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/api/brands")
def brands():
    return {
        "brands": get_brands()
    }


@app.get("/api/models/{brand}")
def models(brand: str):
    result = get_models(brand)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Brand or models not found"
        )

    return {"brand": brand, "models": result}


@app.post("/api/settings")
def get_settings(request: SettingsRequest):
    try:
        return generate_settings(
            game=request.game.strip(),
            phone_model=request.phone_model.strip(),
            brand=request.brand
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
