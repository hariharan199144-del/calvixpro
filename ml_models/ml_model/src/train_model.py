import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

# Load dataset
foods = pd.read_csv("../data/final_food_dataset.csv")

# Create target score
foods["target_score"] = (
    foods["protein"] * 4
    + foods["fiber"] * 3
    - foods["sugar"] * 2
    - foods["calories"] * 0.03
)

# Features used by ML model
X = foods[
    [
        "calories",
        "protein",
        "carbs",
        "fat",
        "fiber",
        "sugar"
    ]
]

# Target
y = foods["target_score"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print("Accuracy:", accuracy)

# Save model
joblib.dump(
    model,
    "../models/recommendation_model.pkl"
)

print("Model Saved Successfully")