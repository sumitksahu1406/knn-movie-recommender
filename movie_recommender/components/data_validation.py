import pandas as pd

from movie_recommender.logger import logger
from movie_recommender.exception import RecommenderException
from movie_recommender.entity.config_entity import DataValidationConfig

REQUIRED_MOVIE_COLUMNS = {"movieId", "title", "genres"}
REQUIRED_RATING_COLUMNS = {"userId", "movieId", "rating"}


class DataValidation:
    def __init__(self, config: DataValidationConfig):
        self.config = config

    def load_data(self):
        movies = pd.read_csv(self.config.movies_file)
        ratings = pd.read_csv(self.config.ratings_file)
        logger.info(f"Loaded movies {movies.shape} and ratings {ratings.shape}")
        return movies, ratings

    def validate(self, movies: pd.DataFrame, ratings: pd.DataFrame) -> list:
        errors = []

        missing = REQUIRED_MOVIE_COLUMNS - set(movies.columns)
        if missing:
            errors.append(f"movies.csv is missing columns: {missing}")

        missing = REQUIRED_RATING_COLUMNS - set(ratings.columns)
        if missing:
            errors.append(f"ratings.csv is missing columns: {missing}")

        if errors:
            return errors

        if ratings[["userId", "movieId", "rating"]].isnull().any().any():
            errors.append("ratings.csv has empty values")

        if not ratings["rating"].between(0.5, 5.0).all():
            errors.append("ratings.csv has ratings outside 0.5 to 5.0")

        unknown = set(ratings["movieId"]) - set(movies["movieId"])
        if unknown:
            errors.append(f"{len(unknown)} rated movies are missing from movies.csv")

        return errors

    def filter_popular(self, ratings: pd.DataFrame) -> pd.DataFrame:
        counts = ratings.groupby("movieId").size()
        popular = counts[counts >= self.config.min_ratings_per_movie].index
        filtered = ratings[ratings["movieId"].isin(popular)]
        logger.info(
            f"Kept {len(popular)} of {len(counts)} movies "
            f"(>= {self.config.min_ratings_per_movie} ratings): "
            f"{len(filtered)} of {len(ratings)} ratings"
        )
        return filtered

    def run(self) -> None:
        try:
            movies, ratings = self.load_data()

            errors = self.validate(movies, ratings)
            status = "PASSED" if not errors else "FAILED\n" + "\n".join(errors)
            self.config.status_file.write_text(status)
            if errors:
                raise ValueError("Data validation failed: " + "; ".join(errors))
            logger.info("Data validation PASSED")

            clean = self.filter_popular(ratings)
            clean.to_csv(self.config.clean_ratings_file, index=False)
            movies.to_csv(self.config.clean_movies_file, index=False)
            logger.info(f"Saved clean data to {self.config.root_dir}")
        except Exception as e:
            raise RecommenderException(e) from e