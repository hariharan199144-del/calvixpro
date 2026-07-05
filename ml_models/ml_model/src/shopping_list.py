class ShoppingListGenerator:

    def generate(self, meal_plan):

        grocery_items = []

        for meal_name in ["breakfast", "lunch", "snack", "dinner"]:

            meal = meal_plan.get(meal_name, {})

            foods = meal.get("foods", [])

            for food in foods:

                grocery_items.append({
                    "item": food.get("food_name", "Unknown"),
                    "meal": meal_name,
                    "quantity": "100g"
                })

        return grocery_items