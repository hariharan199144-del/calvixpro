import requests

API_URL = "https://api.nal.usda.gov/fdc/v1/foods/search"


def search_food(food_name, api_key):

    params = {
        "query": food_name,
        "pageSize": 1,
        "api_key": api_key
    }

    response = requests.get(API_URL, params=params)

    if response.status_code != 200:
        return None

    data = response.json()

    if len(data["foods"]) == 0:
        return None

    return data["foods"][0]
import pandas as pd
import time

def extract_nutrients(food):

    result = {
        "food_name": food.get("description", ""),
        "calories": 0,
        "protein": 0,
        "carbs": 0,
        "fat": 0,
        "fiber": 0,
        "sugar": 0,
        "sodium": 0
    }

    for nutrient in food.get("foodNutrients", []):

        name = nutrient.get("nutrientName", "").lower()
        value = nutrient.get("value", 0)

        if "energy" in name:
            result["calories"] = value

        elif "protein" in name:
            result["protein"] = value

        elif "carbohydrate" in name:
            result["carbs"] = value

        elif "lipid" in name or "fat" == name:
            result["fat"] = value

        elif "fiber" in name:
            result["fiber"] = value

        elif "sugars" in name:
            result["sugar"] = value

        elif "sodium" in name:
            result["sodium"] = value

    return result


def build_food_database(api_key):

    food_list = [
        "apple",
        "banana",
        "rice",
        "brown rice",
        "oats",
        "dal",
        "lentils",
        "milk",
        "egg",
        "paneer",
        "chicken breast",
        "fish",
        "spinach",
        "broccoli",
        "potato",
        "sweet potato",
        "carrot",
        "tomato",
        "orange",
        "almonds"
    ]

    foods = []

    for item in food_list:

        print("Downloading:", item)

        food = search_food(item, api_key)

        if food:

            foods.append(extract_nutrients(food))

        time.sleep(0.5)

    df = pd.DataFrame(foods)

    df["diet_type"] = "veg"

    df.loc[
        df["food_name"].str.contains(
            "chicken|fish|egg",
            case=False,
            na=False
        ),
        "diet_type"
    ] = "non_veg"

    df.to_csv("../data/final_food_dataset.csv", index=False)

    print("Food database created successfully.")

    return df