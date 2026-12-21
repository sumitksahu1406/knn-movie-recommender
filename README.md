# 🎬 KNN Movie Recommender

Item-based collaborative filtering on the [MovieLens](https://grouplens.org/datasets/movielens/) dataset, built as a modular ML pipeline with a Streamlit web app and Docker.

Pick a movie you like, and the app recommends movies that the same people also rated highly.

## How it works

Each movie is a vector of ratings from 606 users. Two movies are "similar" when the same users rated them in a similar way, measured with **cosine similarity**. A **K-Nearest Neighbours** model finds the closest movies.

Example: *Toy Story (1995)* → Toy Story 2, Jurassic Park, Independence Day, Star Wars IV, Forrest Gump

## Pipeline

```
config.yaml
   │
   ▼
1. Data Ingestion       download + unzip MovieLens (ml-latest-small)
2. Data Validation      schema, nulls, rating range; keep movies with ≥ 50 ratings
3. Data Transformation  movie × user matrix (450 × 606, 84.8% sparse)
4. Model Trainer        NearestNeighbors (cosine) + sanity check
   │
   ▼
artifacts/  →  Streamlit app
```

## Project structure

```
├── config/config.yaml          # all paths and settings
├── movie_recommender/
│   ├── components/             # one class per pipeline stage
│   ├── config/configuration.py # reads config, builds stage configs
│   ├── entity/config_entity.py # frozen dataclasses per stage
│   ├── logger/  exception/  utils/  constants/
├── notebooks/research.ipynb    # original experiment
├── main.py                     # runs the full training pipeline
├── app.py                      # Streamlit app
└── Dockerfile
```

## Run locally

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python main.py          # train: creates artifacts/
streamlit run app.py    # serve: http://localhost:8501
```

## Run with Docker

```bash
docker build -t movie-recommender .
docker run -p 8501:8501 movie-recommender
```
The image trains the model during the build, so it's ready to serve immediately.

## Tech stack

Python 3.12 · pandas · scikit-learn · SciPy · Streamlit · Docker

## Next steps

- Hybrid model (add genre features to reduce popularity bias)
- Offline evaluation (precision@k on held-out ratings)
- Scale up to MovieLens 25M

## Dataset

F. Maxwell Harper and Joseph A. Konstan. 2015. *The MovieLens Datasets: History and Context.* ACM TiiS. Data from [GroupLens](https://grouplens.org/datasets/movielens/).