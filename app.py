import streamlit as st
import pandas as pd
import re

from filter_movies import filter_movies
from hybrid_recommender import hybrid_recommendations


# --------------------------------------------------
# HELPERS
# --------------------------------------------------
def normalize_text(text):
    text = text.lower()
    text = re.sub(r"\(.*?\)", "", text)   # remove (1995), (a.k.a ...)
    text = re.sub(r"[^a-z0-9 ]", "", text)
    return text.strip()


def safe_year(val):
    return int(val) if pd.notna(val) else "N/A"


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(page_title="Movie Recommendation System", layout="wide")

# --------------------------------------------------
# LOAD CSS
# --------------------------------------------------
with open("styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
df = pd.read_csv("data/final/movies_enriched_clean.csv")

# --------------------------------------------------
# LANGUAGE NORMALIZATION
# --------------------------------------------------
LANGUAGE_MAP = {
    "en": "English", "hi": "Hindi", "ta": "Tamil", "te": "Telugu",
    "fr": "French", "es": "Spanish", "de": "German", "it": "Italian",
    "ja": "Japanese", "ko": "Korean", "zh": "Chinese", "cn": "Chinese",
    "ru": "Russian", "ar": "Arabic", "pt": "Portuguese",
    "bn": "Bengali", "pa": "Punjabi", "ur": "Urdu",
    "ml": "Malayalam", "kn": "Kannada", "mr": "Marathi",
    "gu": "Gujarati", "or": "Odia", "as": "Assamese",
    "nl": "Dutch", "sv": "Swedish", "no": "Norwegian",
    "nb": "Norwegian Bokmål", "da": "Danish", "fi": "Finnish",
    "pl": "Polish", "cs": "Czech", "hu": "Hungarian",
    "af": "Afrikaans", "bs": "Bosnian", "is": "Icelandic",
    "et": "Estonian", "mn": "Mongolian", "ps": "Pashto",
    "bo": "Tibetan", "ca": "Catalan",
}

def normalize_language(lang):
    if pd.isna(lang):
        return None

    lang = str(lang).strip().lower()

    if lang.replace(".", "", 1).isdigit():
        return None

    if lang in LANGUAGE_MAP:
        return LANGUAGE_MAP[lang]

    if len(lang) > 3:
        return lang.title()

    return None

df["language"] = df["language"].apply(normalize_language)
df = df[df["language"].notna()]

# --------------------------------------------------
# BASIC VALIDATION
# --------------------------------------------------
required = {"title", "genres", "language", "release_year", "rating"}
if not required.issubset(df.columns):
    st.error("Dataset missing required columns")
    st.stop()

# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------
HOME_GENRES = ["Action Hits", "Drama", "Sci-Fi", "Comedy Gold", "Thriller"]

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "selected_movie" not in st.session_state:
    st.session_state.selected_movie = None

# --------------------------------------------------
# HEADER
# --------------------------------------------------
st.markdown('<div class="main-title">🎬 CineSense– Movie discovery platform </div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">AI-powered hybrid movie recommendations System</div>', unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------
st.sidebar.header("🎯 Find Your Taste")

all_genres = sorted({g for s in df["genres"] for g in s.split("|")})

category = st.sidebar.selectbox("Category", ["All"] + all_genres)

languages = st.sidebar.multiselect(
    "Language",
    sorted(df["language"].unique()),
    default=[]
)

year_range = st.sidebar.slider(
    "Release Year",
    int(df["release_year"].min()),
    int(df["release_year"].max()),
    (2010, 2023)
)

active_languages = df["language"].unique().tolist() if not languages else languages

# --------------------------------------------------
# SEARCH
# --------------------------------------------------
search_query = st.text_input("🔍 Explore Movies", placeholder="Find your next watch")

# --------------------------------------------------
# MOVIE CARD
# --------------------------------------------------
def movie_card(row, prefix):
    st.markdown(
        f"""
        <div class="card">
            <div class="poster">{row['title']}</div>
            <div class="card-body">
                ⭐ {row['rating']:.2f}<br>
                <span class="badge">{row['language']}</span>
                <span class="badge">{safe_year(row['release_year'])}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("View More", key=f"{prefix}_{row['title']}"):
        st.session_state.selected_movie = row["title"]

# ==================================================
# SEARCH MODE
# ==================================================
if search_query.strip():

    st.subheader("🎯Personalized Results")

    query_norm = normalize_text(search_query)

    search_df = df[
        df["title"].apply(lambda x: normalize_text(x)).str.contains(query_norm, na=False)
    ].drop_duplicates("title")

    if search_df.empty:
        st.info("No movie found.")
    else:
        for i in range(0, len(search_df.head(8)), 4):
            for col, (_, row) in zip(st.columns(4), search_df.iloc[i:i+4].iterrows()):
                with col:
                    movie_card(row, "search")

# ==================================================
# HOME MODE
# ==================================================
elif category == "All" and not languages:

    st.subheader("🔥 Top Rated Movies")
    top_rated = df.sort_values("rating", ascending=False).drop_duplicates("title").head(8)

    for i in range(0, len(top_rated), 4):
        for col, (_, row) in zip(st.columns(4), top_rated.iloc[i:i+4].iterrows()):
            with col:
                movie_card(row, "top")

    st.subheader("📈 Trending Now")
    trending = (
        df[df["release_year"] >= df["release_year"].max() - 5]
        .sort_values("rating", ascending=False)
        .drop_duplicates("title")
        .head(8)
    )

    for i in range(0, len(trending), 4):
        for col, (_, row) in zip(st.columns(4), trending.iloc[i:i+4].iterrows()):
            with col:
                movie_card(row, "trend")

    for genre in HOME_GENRES:
        genre_df = (
            df[df["genres"].str.contains(genre, case=False, na=False)]
            .sort_values("rating", ascending=False)
            .drop_duplicates("title")
            .head(8)
        )

        if genre_df.empty:
            continue

        st.subheader(f"🎬 Popular {genre} Movies")

        for i in range(0, len(genre_df), 4):
            for col, (_, row) in zip(st.columns(4), genre_df.iloc[i:i+4].iterrows()):
                with col:
                    movie_card(row, f"genre_{genre}")

# ==================================================
# FILTER MODE
# ==================================================
else:
    st.subheader("✨ Your Matches")

    filtered_df = filter_movies(category, active_languages, year_range).drop_duplicates("title")

    if filtered_df.empty:
        st.info("No movies found.")
    else:
        for i in range(0, len(filtered_df.head(16)), 4):
            for col, (_, row) in zip(st.columns(4), filtered_df.iloc[i:i+4].iterrows()):
                with col:
                    movie_card(row, "filtered")

# ==================================================
# RECOMMENDATIONS
# ==================================================
if st.session_state.selected_movie:

    st.markdown("---")
    st.subheader(f"✨ You Might Also Like: {st.session_state.selected_movie}")

    with st.spinner("Finding best recommendations for you..."):
        recs = hybrid_recommendations(
            st.session_state.selected_movie,
            top_n=16
        ).drop_duplicates("title")

    for i in range(0, len(recs), 4):
        for col, (_, row) in zip(st.columns(4), recs.iloc[i:i+4].iterrows()):
            with col:
                st.markdown(
                    f"""
                    <div class="card">
                        <div class="poster">{row['title']}</div>
                        <div class="card-body">
                            ⭐ {row['rating']:.2f}<br>
                            <span class="badge">{row['language']}</span>
                            <span class="badge">{safe_year(row['release_year'])}</span>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown('</div>', unsafe_allow_html=True)            