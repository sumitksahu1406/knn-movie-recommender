from movie_recommender.logger import logger
from movie_recommender.config.configuration import ConfigurationManager
from movie_recommender.components.data_ingestion import DataIngestion
from movie_recommender.components.data_validation import DataValidation
from movie_recommender.components.data_transformation import DataTransformation

try:
    config_manager = ConfigurationManager()

    logger.info(">>>>> Data Ingestion started <<<<<")
    DataIngestion(config_manager.get_data_ingestion_config()).run()

    logger.info(">>>>> Data Validation started <<<<<")
    DataValidation(config_manager.get_data_validation_config()).run()

    logger.info(">>>>> Data Transformation started <<<<<")
    DataTransformation(config_manager.get_data_transformation_config()).run()
    
    logger.info(">>>>> Pipeline completed <<<<<")
except Exception as e:
    logger.exception(e)
    raise e