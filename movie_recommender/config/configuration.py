from pathlib import Path

from movie_recommender.constants import CONFIG_FILE_PATH
from movie_recommender.utils.common import read_yaml, create_directories
from movie_recommender.entity.config_entity import DataIngestionConfig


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