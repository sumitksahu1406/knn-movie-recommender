from movie_recommender.logger import logger
from movie_recommender.config.configuration import ConfigurationManager
from movie_recommender.components.data_ingestion import DataIngestion

STAGE_NAME = "Data Ingestion"

try:
    logger.info(f">>>>> {STAGE_NAME} started <<<<<")
    config = ConfigurationManager().get_data_ingestion_config()
    DataIngestion(config).run()
    logger.info(f">>>>> {STAGE_NAME} completed <<<<<")
except Exception as e:
    logger.exception(e)
    raise e