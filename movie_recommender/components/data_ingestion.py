import os
import urllib.request
import zipfile

from movie_recommender.logger import logger
from movie_recommender.exception import RecommenderException
from movie_recommender.entity.config_entity import DataIngestionConfig


class DataIngestion:
    def __init__(self, config: DataIngestionConfig):
        self.config = config

    def download_file(self) -> None:
        if os.path.exists(self.config.zip_file):
            logger.info(f"Zip already exists, skipping download: {self.config.zip_file}")
            return
        logger.info(f"Downloading {self.config.source_url}")
        urllib.request.urlretrieve(self.config.source_url, self.config.zip_file)
        size_mb = os.path.getsize(self.config.zip_file) / 1_000_000
        logger.info(f"Downloaded {size_mb:.1f} MB to {self.config.zip_file}")

    def extract_zip(self) -> None:
        with zipfile.ZipFile(self.config.zip_file, "r") as z:
            z.extractall(self.config.unzip_dir)
        logger.info(f"Extracted to {self.config.unzip_dir}")

    def run(self) -> None:
        try:
            self.download_file()
            self.extract_zip()
        except Exception as e:
            raise RecommenderException(e) from e