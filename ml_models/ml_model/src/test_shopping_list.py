from meal_planner import MealPlanner
from shopping_list import ShoppingListGenerator
import pandas as pd
import json

foods = pd.DataFrame([
    {"food_name": "OATS"},
    {"food_name": "LENTILS"},
    {"food_name": "BANANA"},
    {"food_name": "RICE"},
    {"food_name": "BROCCOLI"},
    {"food_name": "ALMONDS"},
    {"food_name": "PANEER"},
    {"food_name": "APPLE"},
    {"food_name": "DAL"},
    {"food_name": "MILK"}
])

nutrition = {
    "Calories": 1800
}

planner = MealPlanner()
meal_plan = planner.create_plan(nutrition, foods)

shopping = ShoppingListGenerator()
result = shopping.generate(meal_plan)

print(json.dumps(result, indent=4))