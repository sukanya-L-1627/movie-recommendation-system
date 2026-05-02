import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/final/movies_enriched_clean.csv")

def get_associated_movies(selected_movie, top_n=10, top_k=50):
    """
    Memory-safe association logic:
    - Computes co-watch frequency
    - NO Apriori
    - Production-grade solution
    """

    # Users who watched the selected movie
    users = df[df["title"] == selected_movie]["userId"].unique()
    if len(users) == 0:
        return pd.DataFrame()

    # Movies watched by those users
    subset = df[df["userId"].isin(users)]

    # Count co-watch frequency
    co_watch_counts = (
        subset[subset["title"] != selected_movie]
        .groupby("title")["userId"]
        .nunique()
        .sort_values(ascending=False)
        .head(top_k)
    )

    if co_watch_counts.empty:
        return pd.DataFrame()

    # Normalize score (association strength)
    co_watch_scores = co_watch_counts / co_watch_counts.max()

    # Merge with metadata
    result = (
        df[df["title"].isin(co_watch_scores.index)]
        .groupby(["title", "language", "release_year"])["rating"]
        .mean()
        .reset_index()
    )

    result["association_score"] = result["title"].map(co_watch_scores)

    # Final ranking
    result = result.sort_values(
        ["association_score", "rating"],
        ascending=False
    ).head(top_n)

    return result


# ---- TEST ----
if __name__ == "__main__":
    print(get_associated_movies("Inception (2010)", top_n=10))
