import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/final/movies_enriched_clean.csv")

def filter_movies(category, languages, year_range):
    """
    Filters movies based on:
    - category (genre)
    - language(s)
    - release year range
    """

    # Drop rows with missing year
    data = df.dropna(subset=["release_year"]).copy()
    data["release_year"] = data["release_year"].astype(int)

    # 1️⃣ Category filter
    data = data[data["genres"].str.contains(category, case=False, na=False)]

    # 2️⃣ Language filter
    data = data[data["language"].isin(languages)]

    # 3️⃣ Year filter
    data = data[
        (data["release_year"] >= year_range[0]) &
        (data["release_year"] <= year_range[1])
    ]

    # 4️⃣ Aggregate ratings (display purpose only)
    result = (
        data.groupby(["title", "language", "release_year"])["rating"]
        .mean()
        .reset_index()
        .sort_values("rating", ascending=False)
    )

    return result
if __name__ == "__main__":
    movies = filter_movies(
        category="Sci-Fi",
        languages=["English"],
        year_range=(2010, 2023)
    )

    print(movies.head(10))
