import pandas as pd
import streamlit as st

from movie_recommender.config.configuration import ConfigurationManager
from movie_recommender.utils.common import load_object


@st.cache_resource
def load_artifacts():
    config = ConfigurationManager().get_model_trainer_config()
    model = load_object(config.model_file)
    matrix = load_object(config.matrix_file)
    movies = pd.read_csv(config.movies_file)
    return model, matrix, movies, config.n_recommendations


def recommend(title, model, matrix, movies, n):
    movie_id = movies.loc[movies["title"] == title, "movieId"].iloc[0]
    distances, indices = model.kneighbors(matrix.loc[[movie_id]].values, n_neighbors=n + 1)

    results = []
    for dist, idx in zip(distances[0][1:], indices[0][1:]):
        movie = movies.loc[movies["movieId"] == matrix.index[idx]].iloc[0]
        results.append({
            "Title": movie["title"],
            "Genres": movie["genres"].replace("|", ", "),
            "Similarity": f"{1 - dist:.0%}",
        })
    return pd.DataFrame(results)


st.set_page_config(page_title="Movie Recommender", page_icon="🎬")
st.title("🎬 Movie Recommender")
st.write("Pick a movie you like and get movies that the same people also rated highly.")

model, matrix, movies, n = load_artifacts()
choices = movies[movies["movieId"].isin(matrix.index)].sort_values("title")

selected = st.selectbox("Pick a movie", choices["title"])

if st.button("Recommend"):
    st.subheader(f"Because you liked {selected}")
    st.dataframe(recommend(selected, model, matrix, movies, n), hide_index=True, width="stretch")