from app.schemas import GameObservation
from app.strategy import analyze_game


def test_low_gold_recommends_economy_review():
    result = analyze_game(GameObservation(round=5, gold=4))
    assert result.strategy == "CONSERVE_GOLD"
    assert result.advice


def test_low_hp_is_high_priority():
    result = analyze_game(GameObservation(round=8, gold=12, hp=20))
    assert any(item.priority == "high" for item in result.advice)


def test_empty_shop_does_not_crash():
    result = analyze_game(GameObservation(round=1, gold=0))
    assert result.summary.startswith("Analyzed round 1")
