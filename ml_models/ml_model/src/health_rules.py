HEALTH_RULES = {

    "healthy": {
        "max_sugar": 30,
        "max_sodium": 500,
        "preferred_categories": []
    },

    "diabetes": {
        "max_sugar": 8,
        "max_sodium": 400,
        "preferred_categories": [
            "oats",
            "lentils",
            "dal",
            "spinach",
            "broccoli",
            "brown rice"
        ]
    },

    "obesity": {
        "max_calories": 300,
        "preferred_categories": [
            "vegetables",
            "salad",
            "oats",
            "lentils"
        ]
    },

    "hypertension": {
        "max_sodium": 250,
        "preferred_categories": [
            "banana",
            "spinach",
            "broccoli",
            "oats"
        ]
    },

    "heart_disease": {
        "max_fat": 15,
        "max_sodium": 250,
        "preferred_categories": [
            "fish",
            "oats",
            "almonds",
            "vegetables"
        ]
    },

    "muscle_gain": {
        "preferred_categories": [
            "egg",
            "milk",
            "paneer",
            "chicken",
            "fish"
        ]
    }

}