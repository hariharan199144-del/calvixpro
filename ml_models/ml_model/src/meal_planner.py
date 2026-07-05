class MealPlanner:

    def create_plan(self, nutrition, recommended_foods):

        foods = recommended_foods.to_dict(orient="records")

        breakfast = foods[:2]
        lunch = foods[2:5]
        snack = foods[5:7]
        dinner = foods[7:10]

        return {
            "daily_calorie_target": nutrition["Calories"],

            "breakfast": {
                "foods": breakfast,
                "note": "High-fiber breakfast"
            },

            "lunch": {
                "foods": lunch,
                "note": "Balanced lunch"
            },

            "snack": {
                "foods": snack,
                "note": "Healthy snack"
            },

            "dinner": {
                "foods": dinner,
                "note": "Light dinner"
            }
        }