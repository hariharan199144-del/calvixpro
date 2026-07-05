from recommendation_engine import FoodRecommendationEngine

engine = FoodRecommendationEngine(
    "../data/final_food_dataset.csv"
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

print(foods[
    [
        "food_name",
        "calories",
        "protein",
        "carbs",
        "fat",
        "fiber",
        "sugar",
        "score"
    ]
])