import pandas as pd

df = pd.read_csv("data/final/movies_enriched.csv")

language_map = {
    "en": "English",
    "fr": "French",
    "ja": "Japanese",
    "it": "Italian",
    "es": "Spanish",
    "hi": "Hindi",
    "te": "Telugu",
    "ta": "Tamil",
    "ko": "Korean"
}

df["language"] = df["language"].map(language_map).fillna(df["language"])

df.to_csv(
    "data/final/movies_enriched_clean.csv",
    index=False
)

print("✅ Language cleaned successfully")
print(df["language"].value_counts().head())
