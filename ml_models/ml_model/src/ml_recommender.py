import joblib
import pandas as pd


class MLRecommender:

    def __init__(self, model_path, food_dataset):
        self.model = joblib.load(model_path)
        self.foods = pd.read_csv(food_dataset)

    def recommend(self, user):
        foods = self.foods.copy()

        if user.get("diet_type") == "veg":
            foods = foods[foods["diet_type"] == "veg"]

        features = [
            "calories",
            "protein",
            "carbs",
            "fat",
            "fiber",
            "sugar"
        ]

        foods["ml_score"] = self.model.predict(foods[features])

        foods = foods.sort_values(
            by="ml_score",
            ascending=False
        )

        return foods.head(10)