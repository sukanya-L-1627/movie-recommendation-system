import pandas as pd

def hybrid_recommendations(movie_title, top_n=10):
    df = pd.read_csv("data/final/movies_enriched_clean.csv")

    # --------------------------------------------------
    # AGGREGATE MOVIE RATINGS (THIS IS THE FIX)
    # --------------------------------------------------
    movie_stats = (
        df.groupby("title")
        .agg(
            rating=("rating", "mean"),
            rating_count=("rating", "count"),
            genres=("genres", "first"),
            language=("language", "first"),
            release_year=("release_year", "first")
        )
        .reset_index()
    )

    # --------------------------------------------------
    # Find base movie
    # --------------------------------------------------
    base = movie_stats[movie_stats["title"] == movie_title]
    if base.empty:
        return pd.DataFrame()

    base_genre = base.iloc[0]["genres"].split("|")[0]

    # --------------------------------------------------
    # Similar movies (genre based)
    # --------------------------------------------------
    sim_df = movie_stats[
        (movie_stats["genres"].str.contains(base_genre, case=False, na=False)) &
        (movie_stats["title"] != movie_title)
    ].copy()

    if sim_df.empty:
        return pd.DataFrame()

    # --------------------------------------------------
    # HYBRID SCORE (rating + popularity)
    # --------------------------------------------------
    sim_df["norm_rating"] = sim_df["rating"] / sim_df["rating"].max()
    sim_df["norm_popularity"] = sim_df["rating_count"] / sim_df["rating_count"].max()

    sim_df["final_score"] = (
        0.7 * sim_df["norm_rating"] +
        0.3 * sim_df["norm_popularity"]
    )

    return (
        sim_df.sort_values("final_score", ascending=False)
        .head(top_n)
        [["title", "rating", "language", "release_year"]]
    )
