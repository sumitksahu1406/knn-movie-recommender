from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DataIngestionConfig:
    root_dir: Path
    source_url: str
    zip_file: Path
    unzip_dir: Path


@dataclass(frozen=True)
class DataValidationConfig:
    root_dir: Path
    movies_file: Path
    ratings_file: Path
    clean_ratings_file: Path
    clean_movies_file: Path
    status_file: Path
    min_ratings_per_movie: int

@dataclass(frozen=True)
class DataTransformationConfig:
    root_dir: Path
    clean_ratings_file: Path
    matrix_file: Path

@dataclass(frozen=True)
class ModelTrainerConfig:
    root_dir: Path
    matrix_file: Path
    movies_file: Path
    model_file: Path
    metric: str
    n_recommendations: int