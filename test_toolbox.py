from movie_recommender.logger import logger
from movie_recommender.utils.common import read_yaml, save_object, load_object

logger.info("Logger works!")

save_object("artifacts/test.pkl", {"movie": "Toy Story"})
print(load_object("artifacts/test.pkl"))

try:
    read_yaml("does_not_exist.yaml")
except Exception as e:
    print("Caught:", e)