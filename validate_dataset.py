import pandas as pd

df = pd.read_csv("data/final/movies_enriched.csv")

print("Dataset Shape:", df.shape)
print("\nColumns:", df.columns)

print("\nMissing values:")
print(df.isnull().sum())

print("\nLanguage distribution:")
print(df["language"].value_counts().head())

print("\nRating stats:")
print(df["rating"].describe())
