
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Gaming Settings AI",
    description="PUBG Mobile and Free Fire Settings Platform",
    version="1.0.0"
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
def generate_settings(request: SettingsRequest):
    game = request.game.strip()
    phone = request.phone_model.strip()

    supported_games = ["PUBG Mobile", "Free Fire"]

    if game not in supported_games:
        return {
            "error": "Unsupported game"
        }

    if not phone:
        return {
            "error": "Phone model is required"
        }

    return {
        "game": game,
        "phone_model": phone,
        "status": "device_received",
        "message": "Phone information received. Sensitivity calculation engine is not implemented yet."
    }
