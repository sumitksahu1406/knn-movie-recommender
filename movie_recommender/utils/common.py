import os
import pickle
import yaml

from movie_recommender.logger import logger
from movie_recommender.exception import RecommenderException


def read_yaml(path: str) -> dict:
    try:
        with open(path) as f:
            content = yaml.safe_load(f)
        logger.info(f"Loaded YAML: {path}")
        return content
    except Exception as e:
        raise RecommenderException(e) from e


def create_directories(paths: list) -> None:
    for path in paths:
        os.makedirs(path, exist_ok=True)
        logger.info(f"Created directory: {path}")


def save_object(path: str, obj) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        pickle.dump(obj, f)
    logger.info(f"Saved object: {path}")


def load_object(path: str):
    with open(path, "rb") as f:
        return pickle.load(f)