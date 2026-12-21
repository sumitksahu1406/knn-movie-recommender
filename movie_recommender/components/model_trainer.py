import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors

from movie_recommender.logger import logger
from movie_recommender.exception import RecommenderException
from movie_recommender.entity.config_entity import ModelTrainerConfig
from movie_recommender.utils.common import load_object, save_object


class ModelTrainer:
    def __init__(self, config: ModelTrainerConfig):
        self.config = config

    def train(self, matrix: pd.DataFrame) -> NearestNeighbors:
        model = NearestNeighbors(metric=self.config.metric, algorithm="brute")
        model.fit(csr_matrix(matrix.values))
        logger.info(f"Trained NearestNeighbors (metric={self.config.metric}) on {matrix.shape[0]} movies")
        return model

    def sanity_check(self, model: NearestNeighbors, matrix: pd.DataFrame) -> None:
        movies = pd.read_csv(self.config.movies_file)
        titles = dict(zip(movies["movieId"], movies["title"]))

        test_movie_id = matrix.index[0]
        distances, indices = model.kneighbors(
            matrix.loc[[test_movie_id]].values,
            n_neighbors=self.config.n_recommendations + 1,
        )
        logger.info(f"Sanity check for: {titles[test_movie_id]}")
        for dist, idx in zip(distances[0][1:], indices[0][1:]):
            logger.info(f"   {dist:.3f}  {titles[matrix.index[idx]]}")

    def run(self) -> None:
        try:
            matrix = load_object(self.config.matrix_file)
            model = self.train(matrix)
            save_object(self.config.model_file, model)
            self.sanity_check(model, matrix)
        except Exception as e:
            raise RecommenderException(e) from e