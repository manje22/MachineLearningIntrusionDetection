##This script will be for training the model
##Will be filled out after pipeline and model are ready
##This is only a template

# src/train.py

import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from src.config import (
    TRAIN_DATA_PATH,
    TARGET_COLUMN,
    FEATURE_COLUMNS,
    MODEL_PATH,
    RANDOM_STATE,
    MODEL_DIR
)

from src.pipeline import build_pipeline


def main():
    df = pd.read_csv(TRAIN_DATA_PATH)

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=RANDOM_STATE,
        n_jobs=-1,
        verbose=2
    )

    pipeline = build_pipeline(model)
    pipeline.fit(X_train, y_train)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")


if __name__ == "__main__":
    main()
