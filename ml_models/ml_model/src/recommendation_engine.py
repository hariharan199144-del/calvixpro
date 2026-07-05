import pandas as pd
from health_rules import HEALTH_RULES


class FoodRecommendationEngine:

    def __init__(self, food_dataset):

        self.foods = pd.read_csv(food_dataset)

    def recommend(self, user):

        disease = user["disease"]

        goal = user["goal"]

        diet = user["diet_type"]

        foods = self.foods.copy()

        foods["score"] = 0

        rules = HEALTH_RULES.get(disease, {})

        if "max_sugar" in rules:
            foods = foods[
                foods["sugar"] <= rules["max_sugar"]
            ]

        if "max_sodium" in rules:
            foods = foods[
                foods["sodium"] <= rules["max_sodium"]
            ]

        if "max_calories" in rules:
            foods = foods[
                foods["calories"] <= rules["max_calories"]
            ]

        if "max_fat" in rules:
            foods = foods[
                foods["fat"] <= rules["max_fat"]
            ]

        if diet == "veg":

            foods = foods[
                foods["diet_type"] == "veg"
            ]

        preferred = rules.get("preferred_categories", [])

        for item in preferred:

            foods.loc[
                foods["food_name"].str.contains(
                    item,
                    case=False,
                    na=False
                ),
                "score"
            ] += 50

        if goal == "weight_loss":

            foods["score"] += (
                foods["protein"] * 4
                + foods["fiber"] * 3
                - foods["calories"] * 0.05
                - foods["sugar"] * 2
            )

        elif goal == "muscle_gain":

            foods["score"] += (
                foods["protein"] * 6
                + foods["calories"] * 0.05
            )

        else:

            foods["score"] += (
                foods["protein"] * 3
                + foods["fiber"] * 2
            )

        foods = foods.sort_values(
            by="score",
            ascending=False
        )

        return foods.head(10)