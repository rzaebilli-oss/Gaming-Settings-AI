
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from settings_engine import generate_settings

app = FastAPI(
    title="Gaming Settings AI",
    description="PUBG Mobile and Free Fire Settings Platform",
    version="1.1.0"
)


class SettingsRequest(BaseModel):
    game: str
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
    return {
        "status": "healthy"
    }


@app.post("/api/settings")
def get_settings(request: SettingsRequest):

    try:
        result = generate_settings(
            game=request.game.strip(),
            phone_model=request.phone_model
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
