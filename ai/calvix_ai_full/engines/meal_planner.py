"""Simple meal planner for Calvix."""

from .calorie_calculator import calculate_bmr, calculate_tdee, adjust_calories_for_goal


def generate_daily_targets(user_profile: dict) -> dict:
    bmr = calculate_bmr(
        age=int(user_profile["age"]),
        gender=user_profile["gender"],
        height_cm=float(user_profile["height_cm"]),
        weight_kg=float(user_profile["weight_kg"]),
    )
    tdee = calculate_tdee(bmr, user_profile.get("activity_level") or "sedentary")
    calories = adjust_calories_for_goal(tdee, user_profile.get("goal") or "maintain")
    protein = round(float(user_profile["weight_kg"]) * 1.2, 2)
    water_liters = round(float(user_profile["weight_kg"]) * 0.035, 2)

    return {
        "bmr": bmr,
        "tdee": tdee,
        "target_calories": calories,
        "target_protein_g": protein,
        "target_water_liters": water_liters,
    }


def generate_meal_plan(recommended_foods: list[dict], user_profile: dict) -> dict:
    targets = generate_daily_targets(user_profile)
    food_names = [food.get("name") for food in recommended_foods if food.get("name")]

    return {
        "daily_targets": targets,
        "breakfast": food_names[:3] or ["Oats", "Milk", "Fruit"],
        "lunch": food_names[3:6] or ["Rice", "Dal", "Vegetables"],
        "snack": food_names[6:8] or ["Nuts", "Fruit"],
        "dinner": food_names[8:11] or ["Chapati", "Vegetables", "Curd"],
        "note": "Meal suggestions should be adjusted by a dietitian for serious medical conditions."
    }
