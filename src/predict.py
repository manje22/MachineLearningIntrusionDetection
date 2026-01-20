#This file will be for making predictions using the trained model
##this is only a template

# src/predict.py

import pandas as pd
import joblib
from config import MODEL_PATH, FEATURE_COLUMNS
from pathlib import Path

MODEL_DIR = Path(__file__).resolve().parent.parent / "models"

_model = joblib.load(MODEL_PATH)
_label_encoder = joblib.load(MODEL_DIR / "label_encoder.joblib")


def predict_one(payload: dict):
    df = pd.DataFrame([payload])
    df = df[FEATURE_COLUMNS]
    prediction_encoded = _model.predict(df)[0]
    prediction_label = _label_encoder.inverse_transform([prediction_encoded])[0]
    return prediction_label
