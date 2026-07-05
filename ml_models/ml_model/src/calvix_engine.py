from ml_recommender import MLRecommender
from recipe_matcher import RecipeMatcher
from nutrition_calculator import NutritionCalculator
from meal_planner import MealPlanner
from shopping_list import ShoppingListGenerator

def run_calvix_engine(user):

    engine = MLRecommender(
        "../models/recommendation_model.pkl",
        "../data/final_food_dataset.csv"
    )

    matcher = RecipeMatcher("../data/RecipeNLG_sample.csv")

    nutrition = NutritionCalculator()
    meal_planner = MealPlanner()
    shopping_generator = ShoppingListGenerator()

    foods = engine.recommend(user)

    recipes = matcher.match(foods)

    nutrition_result = nutrition.calculate(user)
    meal_plan = meal_planner.create_plan(nutrition_result, foods)
    shopping_list = shopping_generator.generate(meal_plan)

    explanation = {
        "message": "Gemini quota reached. Showing rule-based explanation.",
        "summary": "These foods were selected using the trained ML model, nutrition values, diet type, calories, protein, fiber, sugar, and sodium.",
        "safety_note": "Consult a doctor or dietitian for medical conditions like diabetes, BP, kidney disease, or heart problems."
    }

    return {
        "nutrition": nutrition_result,
        "meal_plan": meal_plan,
        "recommended_foods": foods.to_dict(orient="records"),
        "recommended_recipes": recipes,
        "shopping_list": shopping_list,
        "explanation": explanation
    }