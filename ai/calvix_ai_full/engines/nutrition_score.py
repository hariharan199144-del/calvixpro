"""Nutrition scoring utilities for Calvix."""


def score_food(food: dict, user_profile: dict | None = None) -> int:
    """Return a simple score from 0 to 100.

    This is a starter scoring model. Later it can be replaced by a trained ML model.
    """
    score = 50
    calories = food.get("calories") or 0
    protein = food.get("protein") or 0
    fiber = food.get("fiber") or 0
    sugar = food.get("sugar") or 0
    sodium = food.get("sodium") or 0

    if protein >= 10:
        score += 15
    if fiber >= 3:
        score += 15
    if sugar > 15:
        score -= 15
    if sodium > 600:
        score -= 10
    if calories > 500:
        score -= 5

    if user_profile:
        conditions = (user_profile.get("medical_conditions") or "").lower()
        if "diabetes" in conditions and sugar > 10:
            score -= 20
        if "blood pressure" in conditions and sodium > 400:
            score -= 20

    return max(0, min(100, score))
