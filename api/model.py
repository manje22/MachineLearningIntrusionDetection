###Load model and make predictions
##loads model only once (not per request)

import joblib
import pandas as pd

from src.config import MODEL_PATH, FEATURE_COLUMNS


class IDSModel:
    def __init__(self):
        self.model = joblib.load(MODEL_PATH)

    def predict(self, payload: dict) -> str:
        df = pd.DataFrame([payload])
        df = df[FEATURE_COLUMNS]
        return self.model.predict(df)[0]


# singleton model instance
ids_model = IDSModel()