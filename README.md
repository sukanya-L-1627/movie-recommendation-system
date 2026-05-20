# Movie Recommendation System

A full end-to-end movie discovery project built with Python and Streamlit. This system merges MovieLens ratings with Kaggle movie metadata, cleans and enriches the dataset, and exposes an interactive recommendation UI that supports search, filtering, and hybrid similarity recommendations.

## Project Overview

This repository demonstrates a complete recommendation pipeline that includes:

- Raw data ingestion from MovieLens and Kaggle
- Data merging and metadata enrichment
- Language normalization and dataset validation
- Interactive Streamlit front-end for movie exploration
- Hybrid recommendation scoring based on genre, rating, and popularity
- Optional recommendation modules for association and item-item similarity

## End-to-End Workflow

1. Prepare raw datasets in `data/movielens/` and `data/kaggle/`.
2. Run `merge_datasets.py` to join MovieLens and Kaggle metadata into `data/final/movies_enriched.csv`.
3. Run `clean_language.py` to normalize language values and create `data/final/movies_enriched_clean.csv`.
4. Optionally run `validate_dataset.py` to inspect dataset quality.
5. Launch the Streamlit app with `streamlit run app.py`.

## How It Works

### Data ingestion and enrichment

- `merge_datasets.py` loads the MovieLens datasets (`movies.csv`, `ratings.csv`, `links.csv`) and Kaggle metadata (`movies_metadata.csv`).
- It links MovieLens movies to Kaggle entries using TMDB IDs and extracts the release year from `release_date`.
- The merged dataset includes movie title, genre, language, release year, user ratings, and movie identifiers.
- The output file is `data/final/movies_enriched.csv`.

### Data cleaning

- `clean_language.py` reads the merged dataset and standardizes `language` values.
- It replaces coded languages such as `en`, `hi`, and `fr` with human-readable names like English, Hindi, and French.
- The cleaned output is saved as `data/final/movies_enriched_clean.csv`, which is the dataset used by the Streamlit app.

### Validation

- `validate_dataset.py` performs basic sanity checks on the merged dataset.
- It reports dataset shape, missing values, language distribution, and rating statistics.
- This step helps detect data problems before launching the UI.

### Streamlit app flow

1. `app.py` loads `data/final/movies_enriched_clean.csv`.
2. It validates that required columns exist: `title`, `genres`, `language`, `release_year`, and `rating`.
3. The app builds an interactive layout with:
   - a search bar for movie title lookup
   - sidebar controls for genre, language, and release year filtering
   - movie cards for top-rated, trending, and category-based discoveries
4. When a user selects a movie, the app calls `hybrid_recommender.py` to generate recommendations.

### Recommendation pipeline

- `filter_movies.py` handles the filtering path when users browse by category, language, and year.
- `hybrid_recommender.py` computes hybrid recommendations using:
  - average rating per movie
  - rating count as a popularity signal
  - primary genre matching
  - a weighted hybrid score: 70% rating, 30% popularity
- The recommendation output shows movies that are similar in genre and strong in rating/popularity.

### Optional recommendation strategies

- `association_rules.py` computes related movies by co-watch frequency among users.
- `movie_similarity.py` computes item-item similarity using cosine similarity on the movie-user rating matrix.
- These modules are available for experimentation beyond the main hybrid approach.

## Features

- Interactive browsing by genre, language, release year, and search query
- Movie cards with ratings, language, and year
- Hybrid recommendations for a selected movie
- Filtered movie discovery and top-rated/trending sections
- Dataset creation and cleaning scripts for reproducibility
- Additional recommendation modules for experimentation

## Installation

### Requirements

- Python 3.9 or newer
- `pip`

### Install dependencies

```bash
pip install -r requirements.txt
```

### Required dataset files

Place the following raw files in the workspace before running data preparation:

- `data/movielens/movies.csv`
- `data/movielens/ratings.csv`
- `data/movielens/links.csv`
- `data/kaggle/movies_metadata.csv`

## Data Preparation

### 1. Merge datasets

`merge_datasets.py` performs the following steps:

- loads MovieLens movie, rating, and link data
- loads Kaggle movie metadata
- maps TMDB IDs between MovieLens and Kaggle
- extracts release year from `release_date`
- joins ratings with movie metadata
- saves `data/final/movies_enriched.csv`

```bash
python merge_datasets.py
```

### 2. Clean language metadata

`clean_language.py` normalizes language codes and saves the cleaned dataset as:

- `data/final/movies_enriched_clean.csv`

```bash
python clean_language.py
```

### 3. Validate the dataset

`validate_dataset.py` performs a simple data quality check and prints:

- dataset shape
- missing values
- language distribution
- rating statistics

```bash
python validate_dataset.py
```

## Architecture and Data Flow

### High-level architecture

The project is organized into three main layers:

1. Data preparation layer
2. Recommendation engine layer
3. Presentation layer

### Data preparation layer

This layer ingests raw datasets, merges metadata, cleans records, and validates output.

- `merge_datasets.py` joins MovieLens ratings and metadata with Kaggle movie metadata.
- `clean_language.py` normalizes language labels and builds the final cleaned dataset.
- `validate_dataset.py` performs quality checks that ensure the app can run reliably.

Output: `data/final/movies_enriched_clean.csv`

### Recommendation engine layer

This layer contains reusable recommendation strategies and filtering tools.

- `filter_movies.py` handles filtering requests from the UI.
- `hybrid_recommender.py` computes personalized recommendations based on genre similarity, rating, and popularity.
- `association_rules.py` computes co-watch relationships for alternative recommendation ideas.
- `movie_similarity.py` computes item-item similarity from user ratings.

This layer is designed to be modular so new recommender strategies can be added without changing the UI.

### Presentation layer

- `app.py` is the Streamlit interface. It orchestrates user interactions, filtering, and recommendation display.
- `styles.css` defines the visual styling for movie cards and layout.

This layer is responsible for the user journey: search, filter, view, and recommendation exploration.

### Data flow

1. Raw data files are loaded from `data/movielens/` and `data/kaggle/`.
2. `merge_datasets.py` merges the raw files into a single enriched dataset.
3. `clean_language.py` normalizes languages and writes the cleaned dataset.
4. `app.py` loads the cleaned dataset and makes it available to the UI.
5. User actions in Streamlit trigger calls to `filter_movies.py` or `hybrid_recommender.py`.
6. Recommendation results are rendered as movie cards in the browser.

### Component responsibilities

- `app.py` – user-facing app flow and UI logic
- `filter_movies.py` – category and metadata filtering
- `hybrid_recommender.py` – hybrid ranking and similarity recommendations
- `merge_datasets.py` – data merge and enrichment
- `clean_language.py` – language normalization pipeline
- `validate_dataset.py` – dataset quality validation
- `association_rules.py` – co-watch association algorithm
- `movie_similarity.py` – collaborative similarity algorithm
- `styles.css` – UI styling and layout

## Module Reference

- `filter_movies.py` – filters movies based on selected genre, languages, and year range
- `hybrid_recommender.py` – returns hybrid recommendations using genre similarity and weighted scoring
- `association_rules.py` – builds co-watch associations from user watch history
- `movie_similarity.py` – computes item-item similarity using cosine similarity on the movie-user rating matrix
- `styles.css` – custom styling for the Streamlit interface

## Usage

### Run app

```bash
streamlit run app.py
```

### Explore the UI

- Use the search box to find movies by title.
- Use the sidebar to filter by category, language, and release year range.
- Click `View More` on any movie card to load hybrid recommendations.
- Scroll through recommended movie cards under the selected movie.

## Notes and Tips

- `app.py` requires the cleaned dataset `data/final/movies_enriched_clean.csv`.
- `filter_movies.py` returns aggregated average ratings for filtered results.
- The hybrid recommendation strategy prioritizes rating quality first and popularity second.
- The repository includes multiple recommendation strategies for experimentation:
  - content filtering via `filter_movies.py`
  - hybrid scoring via `hybrid_recommender.py`
  - association-based recommendations via `association_rules.py`
  - collaborative similarity via `movie_similarity.py`

## Troubleshooting

- If the app fails to start, confirm `data/final/movies_enriched_clean.csv` exists.
- If dataset columns are missing, rerun `merge_datasets.py` and `clean_language.py`.
- For missing dependency errors, rerun `pip install -r requirements.txt`.

## Dependencies

- pandas
- numpy
- scikit-learn
- scipy
- joblib
- streamlit
- python-dateutil

## License

This project does not include a license. Add a license file if you want to share or distribute it publicly.
