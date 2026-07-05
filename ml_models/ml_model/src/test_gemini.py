from gemini_explainer import generate_explanation

GEMINI_API_KEY = "YOUR_API_KEY"

user = {
    "age": 22,
    "height": 172,
    "weight": 72,
    "goal": "weight_loss",
    "disease": "diabetes",
    "diet_type": "veg"
}

foods = [
    {"food_name": "OATS", "score": 91.25},
    {"food_name": "LENTILS", "score": 154.0}
]

recipes = [
    {
        "title": "Homemade Granola",
        "matched_foods": ["oats", "almonds"],
        "score": 2
    }
]

result = generate_explanation(
    GEMINI_API_KEY,
    user,
    foods,
    recipes
)

print(result)