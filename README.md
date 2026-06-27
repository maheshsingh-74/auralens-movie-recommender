# AuraLens Premium — Elite Content Intelligence Engine

AuraLens is a full-stack semantic movie discovery platform driven by content similarity vectors. By processing cinematic metadata datasets, the application maps spatial proximity curves, computes structural affinity distributions, and predicts recommendation neighbors instantly via standard cosine tracking models.

## 🚀 Live Features
* **Semantic Discovery Engine:** Enter a target film catalog entry to instantly isolate its top 5 nearest neighbors based on hybrid metadata metrics.
* **Proximity Distribution Charts:** Interactive horizontal bar graphs tracking calculated vector proximity strength strings dynamically powered by Chart.js.
* **Spatial Mapping Matrix:** High-fidelity scatter analysis plots displaying system popularity indexes against user rating distribution metrics.
* **Developer Sandbox:** A functional interactive live API testing suite featuring click-to-copy relative route endpoints and instant JSON response parsing.
* **Premium Tailwinds UI:** Fully responsive, dark-mode elite interface featuring smooth animated UI state transitions.

---

## 🛠️ Tech Stack
* **Core Pipeline Back-End:** Python 3.x, Flask WSGI Framework
* **Data Processing Core:** Pandas, NumPy, Scikit-Learn (Cosine Similarity Matrices)
* **Client Front-End Suite:** Tailwind CSS (Engine Utility Grid), FontAwesome UI Assets
* **Visualization Layer:** Chart.js (Vector Distribution Systems)

---

## 💻 Local Installation & Setup

Follow these simple steps to spin up the local development cluster environment:

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/auralens-movie-recommender.git](https://github.com/YOUR_USERNAME/auralens-movie-recommender.git)
   cd auralens-movie-recommender# Movie Recommendation App




This project is a Flask-based movie recommender that suggests similar movies using a precomputed vectorized movie dataset and cosine similarity.

## Features
- Search for a movie and view recommended titles
- Browse the full movie matrix in a table view
- Expose a simple API endpoint for recommendations
- Ready for deployment with Flask-compatible entrypoints

## Project Files
- app.py - Main Flask application
- matrix_service.py - Recommendation logic and data loading
- templates/ - HTML templates for the web UI
- movies_clean_production.csv - Cleaned movie dataset
- vectorizer.pkl and vector_matrix.pkl - Precomputed recommendation model assets
- requirements.txt - Python dependencies
- Procfile - Deployment startup command for platforms like Heroku
- runtime.txt - Python runtime version
- wsgi.py - WSGI entrypoint for deployment

## Local Setup
1. Create and activate a virtual environment
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python app.py
   ```
4. Open your browser at:
   ```text
   http://127.0.0.1:5000
   ```

## API Example
Get recommendations for a movie:
```bash
http://127.0.0.1:5000/api/recommend?title=Inception
```

## Deployment
This project includes deployment-friendly files for services such as Render, Railway, or Heroku.

### Recommended deployment steps
- Push this repository to GitHub
- Connect the repository to your hosting platform
- Set the startup command to:
  ```bash
  gunicorn wsgi:app
  ```
- Ensure the platform uses the Python version specified in runtime.txt

## Notes
The recommendation engine depends on the CSV and pickle files included in the project folder. Make sure they remain in the repository when deploying.

