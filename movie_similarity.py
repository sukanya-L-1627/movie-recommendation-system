import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load cleaned dataset
df = pd.read_csv("data/final/movies_enriched_clean.csv")

def get_similar_movies(selected_movie, top_n=10):
    """
    Returns top-N movies similar to the selected movie
    using item-item collaborative filtering
    """

    # Create movie-user matrix
    movie_user_matrix = df.pivot_table(
        index="title",
        columns="userId",
        values="rating"
    ).fillna(0)

    # Compute cosine similarity
    similarity_matrix = cosine_similarity(movie_user_matrix)

    similarity_df = pd.DataFrame(
        similarity_matrix,
        index=movie_user_matrix.index,
        columns=movie_user_matrix.index
    )

    if selected_movie not in similarity_df:
        return pd.DataFrame()

    # Get similarity scores
    scores = (
        similarity_df[selected_movie]
        .sort_values(ascending=False)
        .iloc[1:top_n + 1]
    )

    # Prepare result with metadata
    result = df[df["title"].isin(scores.index)]
    result = (
        result.groupby(["title", "language", "release_year"])["rating"]
        .mean()
        .reset_index()
        .sort_values("rating", ascending=False)
    )

    return result
if __name__ == "__main__":
    movies = get_similar_movies("Inception (2010)", top_n=10)
    print(movies)
