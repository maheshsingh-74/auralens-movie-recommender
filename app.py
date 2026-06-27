import os
from flask import Flask, render_template, request, jsonify
# Import functions from our custom standalone service file
from matrix_service import get_recommendations_data, get_filtered_matrix, movies_filtered

app = Flask(__name__)

# --- ARCHITECTURAL RUNTIME SEARCH OPTIMIZATION INDEX ---
# Pre-computing a quick dictionary lookup map on boot to reduce API latency to O(1)
print("Building global high-performance search optimization index...")
MOVIE_TITLES_LOWERCASE = [str(t).strip() for t in movies_filtered['title'].dropna().tolist()]
SEARCH_CACHE = {title.lower(): title for title in MOVIE_TITLES_LOWERCASE}
print("Search optimization index successfully cached in runtime memory.")


@app.route("/", methods=["GET", "POST"])
def home():
    """Renders the primary elite AuraLens Intelligence recommender engine layout."""
    movie_name = None

    # 1. Handle incoming search via clicking links or suggestions (GET)
    if request.method == "GET" and request.args.get("movie"):
        movie_name = request.args.get("movie")

    # 2. Handle normal home page input form submissions (POST)
    elif request.method == "POST":
        movie_name = request.form.get("movie_input")

    # If a movie name is captured from either method, compute its vector similarities
    if movie_name:
        # Leverage our index dictionary to resolve exact case variants instantly
        resolved_title = SEARCH_CACHE.get(movie_name.lower(), movie_name)
        target, recs = get_recommendations_data(resolved_title)

        if target is None:
            return render_template("index.html", error=recs)

        return render_template("index.html", target=target, recommendations=recs)

    return render_template("index.html")


@app.route("/matrix", methods=["GET"])
def matrix_explorer():
    """Renders the dedicated operational database matrix table page."""
    search_query = request.args.get("search", "")
    genre_filter = request.args.get("genre", "")

    # Process dataset through our clean separate operations engine
    records = get_filtered_matrix(search_query, genre_filter)

    return render_template(
        "matrix.html",
        movies=records,
        search=search_query,
        selected_genre=genre_filter
    )


@app.route("/docs", methods=["GET"])
def api_documentation():
    """Renders the professional engineering API layout panel (docs.html)."""
    return render_template("docs.html")


@app.route("/api/suggest", methods=["GET"])
def get_title_suggestions():
    """High-performance index-assisted dynamic suggestions engine."""
    query = request.args.get("q", "").lower().strip()
    if len(query) < 2:
        return jsonify([])

    # FIXED LINE: Escapes single quotes to protect frontend JavaScript execution strings
    matches = [original.replace("'", "\\'") for lower_title, original in SEARCH_CACHE.items() if query in lower_title][
        :5]
    return jsonify(matches)


@app.route("/api/recommend", methods=["GET"])
def api_recommend_endpoint():
    """Functional programmatic JSON backend mapping for external developer clients."""
    movie_title = request.args.get("title", "").strip()
    if not movie_title:
        return jsonify({"status": "error", "message": "Missing required query string parameter 'title'."}), 400

    resolved_title = SEARCH_CACHE.get(movie_title.lower(), movie_title)

    target, recs = get_recommendations_data(resolved_title)
    if target is None:
        return jsonify({"status": "error", "message": recs}), 404

    return jsonify({
        "status": "success",
        "anchor_matrix": target,
        "nearest_neighbors": recs
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=False)
