from setuptools import setup, find_packages

setup(
    name="movie_recommender",
    version="0.0.1",
    author="Sumit",
    description="Item-based movie recommender built on MovieLens",
    packages=find_packages(),
    python_requires=">=3.10",
)