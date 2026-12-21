from pathlib import Path

PACKAGE = "movie_recommender"

files = [
    f"{PACKAGE}/__init__.py",
    f"{PACKAGE}/components/__init__.py",
    f"{PACKAGE}/components/data_ingestion.py",
    f"{PACKAGE}/components/data_validation.py",
    f"{PACKAGE}/components/data_transformation.py",
    f"{PACKAGE}/components/model_trainer.py",
    f"{PACKAGE}/config/__init__.py",
    f"{PACKAGE}/config/configuration.py",
    f"{PACKAGE}/entity/__init__.py",
    f"{PACKAGE}/entity/config_entity.py",
    f"{PACKAGE}/pipeline/__init__.py",
    f"{PACKAGE}/pipeline/training_pipeline.py",
    f"{PACKAGE}/logger/__init__.py",
    f"{PACKAGE}/exception/__init__.py",
    f"{PACKAGE}/utils/__init__.py",
    f"{PACKAGE}/utils/common.py",
    f"{PACKAGE}/constants/__init__.py",
    "config/config.yaml",
    "main.py",
    "app.py",
    "setup.py",
    "Dockerfile",
    "README.md",
]

for file in files:
    path = Path(file)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.touch()
        print(f"Created {path}")
    else:
        print(f"Skipped {path} (already exists)")