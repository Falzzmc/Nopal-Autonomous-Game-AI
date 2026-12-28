import os
import secrets

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException

from app.schemas import AnalysisResponse, GameObservation
from app.strategy import analyze_game

load_dotenv()
API_TOKEN = os.getenv("API_TOKEN", "")

app = FastAPI(
    title="Nopal Autonomous Game AI",
    version="1.0.0",
    description="A strategy-analysis API. It does not control the game client.",
)


def require_token(authorization: str = Header(default="")) -> None:
    if len(API_TOKEN) < 32:
        raise HTTPException(status_code=503, detail="Server API_TOKEN is not configured securely")
    expected = f"Bearer {API_TOKEN}"
    if not secrets.compare_digest(authorization, expected):
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.get("/")
def root():
    return {
        "name": "Nopal Autonomous Game AI",
        "version": app.version,
        "mode": "strategy-assistant",
        "game_control": False,
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/v1/analyze", response_model=AnalysisResponse, dependencies=[Depends(require_token)])
def analyze(observation: GameObservation):
    return analyze_game(observation)
