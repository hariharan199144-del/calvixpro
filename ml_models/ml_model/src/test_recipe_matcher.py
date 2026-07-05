from recommendation_engine import FoodRecommendationEngine
from recipe_matcher import RecipeMatcher

engine = FoodRecommendationEngine(
    "../data/final_food_dataset.csv"
)

matcher = RecipeMatcher(
    "../data/RecipeNLG_sample.csv"
)

user = {
    "age": 22,
    "height": 172,
    "weight": 72,
    "goal": "weight_loss",
    "disease": "diabetes",
    "diet_type": "veg"
}

foods = engine.recommend(user)

recipes = matcher.match(foods)

print("\nTop Recommended Recipes\n")

for recipe in recipes:
    print("=" * 60)
    print("Title:", recipe["title"])
    print("Matched Foods:", recipe["matched_foods"])
    print("Score:", recipe["score"])
    print()