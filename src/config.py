
# src/config.py

from pathlib import Path

# Project paths

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"

TRAIN_DATA_PATH = DATA_DIR / "Train_data.csv"
MODEL_PATH = MODEL_DIR / "ids_pipeline.joblib"


# Data configuration

TARGET_COLUMN = "class"

NUMERICAL_FEATURES = [
    "duration",
    "src_bytes",
    "dst_bytes",
    "count",
    "srv_count"
]

CATEGORICAL_FEATURES = [
    "protocol_type",
    "service",
    "flag"
]

FEATURE_COLUMNS = NUMERICAL_FEATURES + CATEGORICAL_FEATURES

# Model configuration

RANDOM_STATE = 42