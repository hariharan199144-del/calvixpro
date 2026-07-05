import joblib

model = joblib.load("../models/recommendation_model.pkl")

print("MODEL OBJECT:")
print(model)

print("\nMODEL CLASS:")
print(type(model))

print("\nALGORITHM NAME:")
print(model.__class__.__name__)

print("\nMODULE:")
print(model.__class__.__module__)