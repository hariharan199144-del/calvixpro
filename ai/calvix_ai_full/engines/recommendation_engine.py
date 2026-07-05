"""Rule-based food recommendation engine for Calvix.

This is the first AI layer. It combines food nutrition, disease rules, user goals,
and allergies to produce safe starter recommendations.
"""

import json
from pathlib import Path
from .nutrition_score import score_food

RULES_PATH = Path(__file__).resolve().parents[1] / "rules" / "disease_food_rules.json"
ALLERGY_RULES_PATH = Path(__file__).resolve().parents[1] / "rules" / "allergy_rules.json"


def load_json(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def normalize_text(value: str | None) -> str:
    return (value or "").lower().strip()


def recommend_foods(foods: list[dict], user_profile: dict, limit: int = 10) -> dict:
    disease_rules = load_json(RULES_PATH)
    allergy_rules = load_json(ALLERGY_RULES_PATH)

    conditions = normalize_text(user_profile.get("medical_conditions"))
    allergies = normalize_text(user_profile.get("allergies"))
    preference = normalize_text(user_profile.get("food_preference"))

    avoid_keywords = set()
    prefer_keywords = set()

    for disease, rule in disease_rules.items():
        if disease in conditions:
            avoid_keywords.update(rule.get("avoid_keywords", []))
            prefer_keywords.update(rule.get("prefer_keywords", []))

    for allergy, keywords in allergy_rules.items():
        if allergy in allergies:
            avoid_keywords.update(keywords)

    recommended = []
    avoid = []

    for food in foods:
        name = normalize_text(food.get("name"))
        category = normalize_text(food.get("category"))
        combined_text = f"{name} {category}"

        if preference == "vegetarian" and any(word in combined_text for word in ["chicken", "fish", "beef", "pork", "meat"]):
            avoid.append({**food, "reason": "Not suitable for vegetarian preference"})
            continue

        if any(keyword in combined_text for keyword in avoid_keywords):
            avoid.append({**food, "reason": "May not suit your health profile or allergies"})
            continue

        food_score = score_food(food, user_profile)
        if any(keyword in combined_text for keyword in prefer_keywords):
            food_score += 10

        recommended.append({**food, "score": min(100, food_score)})

    recommended = sorted(recommended, key=lambda item: item.get("score", 0), reverse=True)
    return {
        "recommended_foods": recommended[:limit],
        "foods_to_avoid": avoid[:limit],
        "disclaimer": "This is nutrition guidance only and not a medical diagnosis. Consult a qualified healthcare professional for medical decisions."
    }
