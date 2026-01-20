# src/train.py

import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import xgboost as xgb


from config import (
    TRAIN_DATA_PATH,
    TARGET_COLUMN,
    FEATURE_COLUMNS,
    MODEL_PATH,
    RANDOM_STATE,
    MODEL_DIR,
    DATA_DIR
)

from pipeline import build_pipeline


def main():
    df = pd.read_csv(TRAIN_DATA_PATH)

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    # Encode target labels
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=y_encoded
    )

    model = xgb.XGBClassifier(
        n_estimators=100,
        random_state=RANDOM_STATE,
        learning_rate=0.1,
        max_depth=7,
        verbose=2
    )

    pipeline = build_pipeline(model)
    pipeline.fit(X_train, y_train)

    test_data = X_test.copy()
    test_data[TARGET_COLUMN] = label_encoder.inverse_transform(y_test)
    test_csv_path = DATA_DIR / "Test_data.csv"
    test_data.to_csv(test_csv_path, index=False)
    print(f"Test data saved to {test_csv_path}")

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, MODEL_PATH)
    joblib.dump(label_encoder, MODEL_DIR / "label_encoder.joblib")
    print(f"Model saved to {MODEL_PATH}")


if __name__ == "__main__":
    main()
