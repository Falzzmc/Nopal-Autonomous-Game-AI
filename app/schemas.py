from typing import Literal

from pydantic import BaseModel, Field


class HeroObservation(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    cost: int | None = Field(default=None, ge=1, le=10)
    stars: int = Field(default=1, ge=1, le=3)
    synergies: list[str] = Field(default_factory=list, max_length=8)


class GameObservation(BaseModel):
    round: int = Field(ge=0, le=100)
    gold: int = Field(ge=0, le=999)
    hp: int | None = Field(default=None, ge=0, le=100)
    level: int | None = Field(default=None, ge=1, le=20)
    phase: Literal["shop", "combat", "preparation", "unknown"] = "unknown"
    shop: list[HeroObservation] = Field(default_factory=list, max_length=20)
    board: list[HeroObservation] = Field(default_factory=list, max_length=20)
    synergy_counts: dict[str, int] = Field(default_factory=dict)


class Advice(BaseModel):
    priority: Literal["low", "normal", "high"]
    title: str
    explanation: str


class AnalysisResponse(BaseModel):
    strategy: str
    summary: str
    advice: list[Advice]
    disclaimer: str = "Suggestions only; verify the game state and decide manually."
