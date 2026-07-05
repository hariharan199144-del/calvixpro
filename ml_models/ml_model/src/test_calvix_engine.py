from calvix_engine import run_calvix_engine

user = {
    "age": 22,
    "height": 172,
    "weight": 72,
    "goal": "weight_loss",
    "disease": "diabetes",
    "diet_type": "veg"
}

result = run_calvix_engine(user)

import json
print(json.dumps(result, indent=4))