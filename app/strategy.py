from app.schemas import Advice, AnalysisResponse, GameObservation


def analyze_game(game: GameObservation) -> AnalysisResponse:
    """Return conservative, explainable suggestions from supplied observations."""
    advice: list[Advice] = []

    if game.phase == "unknown":
        advice.append(Advice(
            priority="normal",
            title="Confirm the game phase",
            explanation="The phase is unknown. Check whether the screen is in shop, preparation, or combat before making a decision.",
        ))

    if not game.shop:
        advice.append(Advice(
            priority="normal",
            title="Review the shop manually",
            explanation="No shop units were included in the observation, so this analysis cannot compare purchase options.",
        ))

    if game.gold < 10:
        strategy = "CONSERVE_GOLD"
        advice.append(Advice(
            priority="normal",
            title="Review your economy",
            explanation="Your supplied gold value is below 10. Compare the value of spending now with preserving resources for a later round.",
        ))
    else:
        strategy = "FLEXIBLE_ECONOMY"
        advice.append(Advice(
            priority="low",
            title="Compare options before spending",
            explanation="Your supplied gold value is at least 10. Consider board strength, upgrade chances, and synergy value before spending.",
        ))

    if game.hp is not None and game.hp <= 30:
        advice.append(Advice(
            priority="high",
            title="Prioritize immediate stability",
            explanation="The supplied HP value is low. Review whether improving the current board is more important than saving resources.",
        ))

    if game.synergy_counts:
        strongest = max(game.synergy_counts.items(), key=lambda item: item[1])
        advice.append(Advice(
            priority="low",
            title=f"Review {strongest[0]} synergy",
            explanation=f"The observation lists {strongest[1]} unit(s) for this synergy. Check whether available units can strengthen it without weakening the board.",
        ))

    if not advice:
        advice.append(Advice(
            priority="low",
            title="Gather more information",
            explanation="The observation contains limited strategic information. Add shop, board, and synergy details for a more useful analysis.",
        ))

    return AnalysisResponse(
        strategy=strategy,
        summary=f"Analyzed round {game.round} with {game.gold} gold.",
        advice=advice,
    )
