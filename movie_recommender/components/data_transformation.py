import pandas as pd

from movie_recommender.logger import logger
from movie_recommender.exception import RecommenderException
from movie_recommender.entity.config_entity import DataTransformationConfig
from movie_recommender.utils.common import save_object


class DataTransformation:
    def __init__(self, config: DataTransformationConfig):
        self.config = config

    def build_matrix(self, ratings: pd.DataFrame) -> pd.DataFrame:
        matrix = ratings.pivot_table(index="movieId", columns="userId", values="rating")
        matrix = matrix.fillna(0)

        n_movies, n_users = matrix.shape
        filled = (matrix > 0).sum().sum()
        sparsity = 1 - filled / (n_movies * n_users)
        logger.info(f"Movie-user matrix: {n_movies} movies x {n_users} users")
        logger.info(f"Sparsity: {sparsity:.1%} of cells are empty")
        return matrix

    def run(self) -> None:
        try:
            ratings = pd.read_csv(self.config.clean_ratings_file)
            matrix = self.build_matrix(ratings)
            save_object(self.config.matrix_file, matrix)
        except Exception as e:
            raise RecommenderException(e) from e