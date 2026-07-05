from nutrition_calculator import NutritionCalculator

calculator = NutritionCalculator()

user = {
    "age": 22,
    "height": 172,
    "weight": 72,
    "goal": "weight_loss"
}

result = calculator.calculate(user)

print(result)