#This file will be for making predictions using the trained model
##this is only a template

# src/predict.py

import pandas as pd
import joblib
from src.config import MODEL_PATH, FEATURE_COLUMNS


_model = joblib.load(MODEL_PATH)


def predict_one(payload: dict):
    df = pd.DataFrame([payload])
    df = df[FEATURE_COLUMNS]
    return _model.predict(df)[0]
