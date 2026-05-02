import pandas as pd

# -------------------------------
# Load MovieLens data
# -------------------------------
movies = pd.read_csv("data/movielens/movies.csv")
ratings = pd.read_csv("data/movielens/ratings.csv")
links = pd.read_csv("data/movielens/links.csv")

# -------------------------------
# Load Kaggle metadata
# -------------------------------
metadata = pd.read_csv(
    "data/kaggle/movies_metadata.csv",
    low_memory=False
)

# Keep only required columns
metadata = metadata[[
    "id", "original_language", "release_date"
]]

# Convert tmdb id to numeric
metadata["id"] = pd.to_numeric(metadata["id"], errors="coerce")
links["tmdbId"] = pd.to_numeric(links["tmdbId"], errors="coerce")

# -------------------------------
# Merge MovieLens + Kaggle
# -------------------------------
movies_links = movies.merge(links, on="movieId", how="left")
movies_meta = movies_links.merge(
    metadata,
    left_on="tmdbId",
    right_on="id",
    how="left"
)

# -------------------------------
# Extract release year
# -------------------------------
movies_meta["release_year"] = (
    movies_meta["release_date"]
    .str.extract(r"(\d{4})")
)

# -------------------------------
# Merge ratings
# -------------------------------
final_df = ratings.merge(
    movies_meta,
    on="movieId",
    how="left"
)

# -------------------------------
# Clean & rename columns
# -------------------------------
final_df = final_df[[
    "movieId",
    "title",
    "genres",
    "original_language",
    "release_year",
    "userId",
    "rating"
]]

final_df.rename(
    columns={"original_language": "language"},
    inplace=True
)

# -------------------------------
# Drop rows without language
# -------------------------------
final_df = final_df.dropna(subset=["language"])

# -------------------------------
# Save final dataset
# -------------------------------
final_df.to_csv(
    "data/final/movies_enriched.csv",
    index=False
)

print("✅ Final dataset created successfully!")
print(final_df.head())
