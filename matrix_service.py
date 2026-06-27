import os
import pickle
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Define structural absolute file system paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "movies_clean_production.csv")
VEC_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")
MATRIX_PATH = os.path.join(BASE_DIR, "vector_matrix.pkl")

# --- CENTRALIZED RUNTIME SYSTEM LOADING ---
# These run exactly once when the server boots, saving CPU memory cycles
movies_filtered = pd.read_csv(CSV_PATH)

with open(VEC_PATH, "rb") as f:
    cv = pickle.load(f)

with open(MATRIX_PATH, "rb") as f:
    vector_matrix = pickle.load(f)


def get_recommendations_data(movie_title):
    """
    Computes text vector similarities cross-referenced against
    global logarithmic popularity curves to find the top 5 match indices.
    """
    try:
        movie_idx = movies_filtered[movies_filtered['title'].str.lower() == movie_title.lower()].index[0]
    except IndexError:
        return None, f"Query entity '{movie_title}' not mapped within active local cluster matrices."

    target_vector = vector_matrix[movie_idx]
    similarity_scores = cosine_similarity(target_vector, vector_matrix).flatten()

    scored_movies = []
    for idx, sim_score in enumerate(similarity_scores):
        if idx == movie_idx:
            continue

        row = movies_filtered.iloc[idx]

        # Logarithmic curve prevents new/unvoted entries from artificially cluttering top suggestions
        popularity_boost = np.log1p(row['popularity']) * 0.05
        hybrid_score = sim_score + popularity_boost
        scored_movies.append((idx, sim_score, hybrid_score))

    # Sort descending by calculated hybrid threshold metrics
    top_matches = sorted(scored_movies, key=lambda x: x[2], reverse=True)[:5]

    input_movie_info = {
        'title': movies_filtered.iloc[movie_idx]['title'],
        'popularity': float(movies_filtered.iloc[movie_idx]['popularity']),
        'vote_average': float(movies_filtered.iloc[movie_idx]['vote_average'])
    }

    recommendations = []
    for index, raw_sim, hybrid in top_matches:
        movie_row = movies_filtered.iloc[index]
        scaled_percentage = int(min((hybrid / 0.50) * 100, 100))

        recommendations.append({
            'title': movie_row['title'],
            'similarity_raw': float(raw_sim),
            'match_percentage': f"{max(scaled_percentage, 0)}% Core Match",
            'popularity': round(float(movie_row['popularity']), 2),
            'vote_average': round(float(movie_row['vote_average']), 2),
            'vote_count': int(movie_row['vote_count']),
            'genres': movie_row['genres']
        })

    return input_movie_info, recommendations


def get_filtered_matrix(search_query=None, genre_filter=None):
    """
    Filters, queries, and builds clean JSON dictionary rows dynamically
    for the standalone HTML table matrix dashboard layout panel.
    """
    df_display = movies_filtered.copy()

    # Apply title text queries securely if parameters exist
    if search_query and str(search_query).strip():
        df_display = df_display[
            df_display['title'].str.lower().str.contains(str(search_query).lower().strip(), na=False)]

    # Apply precise genre intersection rules securely if parameters exist
    if genre_filter and str(genre_filter).strip():
        df_display = df_display[
            df_display['genres'].str.lower().str.contains(str(genre_filter).lower().strip(), na=False)]

    # Return top 100 entries to prevent front-end browser lag
    return df_display.head(100).to_dict(orient="records")
