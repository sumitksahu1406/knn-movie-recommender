import os
import urllib.request
import zipfile

URL = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
DATA_DIR = "data"
ZIP_PATH = os.path.join(DATA_DIR, "ml-latest-small.zip")

os.makedirs(DATA_DIR, exist_ok=True)

print("Downloading...")
urllib.request.urlretrieve(URL, ZIP_PATH)

print("Unzipping...")
with zipfile.ZipFile(ZIP_PATH, "r") as z:
    z.extractall(DATA_DIR)

print("Done! Files:", os.listdir(os.path.join(DATA_DIR, "ml-latest-small")))