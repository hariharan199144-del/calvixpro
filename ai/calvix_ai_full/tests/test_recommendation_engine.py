from ai.engines.recommendation_engine import recommend_foods


def test_recommendation_engine_basic():
    foods = [
        {"name": "Oats", "calories": 150, "protein": 5, "fiber": 4, "sugar": 1, "sodium": 5},
        {"name": "Soft Drink", "calories": 180, "protein": 0, "fiber": 0, "sugar": 35, "sodium": 20},
    ]
    profile = {"medical_conditions": "diabetes", "allergies": "none", "food_preference": "vegetarian"}
    result = recommend_foods(foods, profile)
    assert result["recommended_foods"][0]["name"] == "Oats"
