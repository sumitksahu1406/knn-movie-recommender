from pathlib import Path

from movie_recommender.constants import CONFIG_FILE_PATH
from movie_recommender.utils.common import read_yaml, create_directories
from movie_recommender.entity.config_entity import DataIngestionConfig, DataValidationConfig, DataTransformationConfig, ModelTrainerConfig


class ConfigurationManager:
    def __init__(self, config_path: Path = CONFIG_FILE_PATH):
        self.config = read_yaml(config_path)
        create_directories([self.config["artifacts_root"]])

    def get_data_ingestion_config(self) -> DataIngestionConfig:
        c = self.config["data_ingestion"]
        create_directories([c["root_dir"]])
        return DataIngestionConfig(
            root_dir=Path(c["root_dir"]),
            source_url=c["source_url"],
            zip_file=Path(c["zip_file"]),
            unzip_dir=Path(c["unzip_dir"]),
        )

    def get_data_validation_config(self) -> DataValidationConfig:
        c = self.config["data_validation"]
        create_directories([c["root_dir"]])
        return DataValidationConfig(
            root_dir=Path(c["root_dir"]),
            movies_file=Path(c["movies_file"]),
            ratings_file=Path(c["ratings_file"]),
            clean_ratings_file=Path(c["clean_ratings_file"]),
            clean_movies_file=Path(c["clean_movies_file"]),
            status_file=Path(c["status_file"]),
            min_ratings_per_movie=c["min_ratings_per_movie"],
        )

    def get_data_transformation_config(self) -> DataTransformationConfig:
        c = self.config["data_transformation"]
        create_directories([c["root_dir"]])
        return DataTransformationConfig(
            root_dir=Path(c["root_dir"]),
            clean_ratings_file=Path(c["clean_ratings_file"]),
            matrix_file=Path(c["matrix_file"]),
        )
    
    def get_model_trainer_config(self) -> ModelTrainerConfig:
        c = self.config["model_trainer"]
        create_directories([c["root_dir"]])
        return ModelTrainerConfig(
            root_dir=Path(c["root_dir"]),
            matrix_file=Path(c["matrix_file"]),
            movies_file=Path(c["movies_file"]),
            model_file=Path(c["model_file"]),
            metric=c["metric"],
            n_recommendations=c["n_recommendations"],
        )