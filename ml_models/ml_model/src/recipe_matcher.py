import pandas as pd


class RecipeMatcher:

    def __init__(self, recipe_file):

        self.recipes = pd.read_csv(recipe_file)

        self.recipes = self.recipes[
            ["title", "NER", "directions"]
        ]

        self.recipes = self.recipes.dropna()

    def match(self, recommended_foods):

        food_names = (
            recommended_foods["food_name"]
            .astype(str)
            .str.lower()
            .tolist()
        )

        matched = []

        for _, recipe in self.recipes.iterrows():

            ingredients = str(recipe["NER"]).lower()

            score = 0

            matched_foods = []

            for food in food_names:

                if food in ingredients:

                    score += 1

                    matched_foods.append(food)

            if score > 0:

                matched.append({

                    "title": recipe["title"],

                    "ingredients": recipe["NER"],

                    "directions": recipe["directions"],

                    "matched_foods": matched_foods,

                    "score": score

                })

        matched = sorted(
            matched,
            key=lambda x: x["score"],
            reverse=True
        )

        return matched[:10]