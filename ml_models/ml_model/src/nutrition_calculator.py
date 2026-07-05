class NutritionCalculator:

    def calculate(self, user):

        age = user["age"]
        height = user["height"]      # cm
        weight = user["weight"]      # kg
        goal = user["goal"]

        # -------------------------
        # BMI
        # -------------------------

        bmi = weight / ((height / 100) ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        # -------------------------
        # BMR (Male)
        # -------------------------

        bmr = (
            10 * weight +
            6.25 * height -
            5 * age +
            5
        )

        # Light activity
        calories = bmr * 1.375

        # Goal adjustment

        if goal == "weight_loss":
            calories -= 500

        elif goal == "weight_gain":
            calories += 400

        # -------------------------
        # Macronutrients
        # -------------------------

        protein = weight * 1.5

        fat = weight * 0.8

        carbs = (
            calories -
            protein * 4 -
            fat * 9
        ) / 4

        # -------------------------
        # Water
        # -------------------------

        water = weight * 35 / 1000

        return {

            "BMI": round(bmi, 2),

            "Category": category,

            "Calories": round(calories),

            "Protein": round(protein),

            "Carbs": round(carbs),

            "Fat": round(fat),

            "Water": round(water, 2)

        }