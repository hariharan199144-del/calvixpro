"""Calorie and BMI utilities for Calvix.

These functions are simple deterministic helpers. They are not medical diagnosis tools.
"""


def calculate_bmi(height_cm: float, weight_kg: float) -> float:
    if height_cm <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be positive values")
    height_m = height_cm / 100
    return round(weight_kg / (height_m * height_m), 2)


def calculate_bmr(age: int, gender: str, height_cm: float, weight_kg: float) -> float:
    """Mifflin-St Jeor BMR estimate."""
    gender_normalized = gender.lower().strip()
    if gender_normalized in ["male", "m"]:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    elif gender_normalized in ["female", "f"]:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    else:
        # Neutral estimate when gender is not specified.
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 78
    return round(bmr, 2)


def calculate_tdee(bmr: float, activity_level: str) -> float:
    multipliers = {
        "sedentary": 1.2,
        "light": 1.375,
        "lightly active": 1.375,
        "moderate": 1.55,
        "moderately active": 1.55,
        "very active": 1.725,
        "extra active": 1.9,
    }
    multiplier = multipliers.get(activity_level.lower().strip(), 1.2)
    return round(bmr * multiplier, 2)


def adjust_calories_for_goal(tdee: float, goal: str) -> float:
    goal_normalized = goal.lower().strip()
    if "loss" in goal_normalized or "lose" in goal_normalized:
        return round(tdee - 400, 2)
    if "gain" in goal_normalized or "muscle" in goal_normalized:
        return round(tdee + 300, 2)
    return round(tdee, 2)
