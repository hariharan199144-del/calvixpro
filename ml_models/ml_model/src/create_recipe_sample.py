import pandas as pd

print("Reading RecipeNLG dataset...")

df = pd.read_csv(
    "../data/RecipeNLG_dataset.csv",
    nrows=50000
)

print("Saving sample dataset...")

df.to_csv(
    "../data/RecipeNLG_sample.csv",
    index=False
)

print("Done!")
print(df.shape)