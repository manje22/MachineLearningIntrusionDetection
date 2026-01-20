###Load model and make predictions
##loads model only once (not per request)

import joblib
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = PROJECT_ROOT / "models"
MODEL_PATH = MODEL_DIR / "ids_pipeline.joblib"
FEATURE_COLUMNS = [
    "duration",
    "src_bytes",
    "dst_bytes",
    "land",
    "wrong_fragment",
    "urgent",
    "hot",
    "num_failed_logins",
    "logged_in",
    "num_compromised",
    "root_shell",
    "su_attempted",
    "num_root",
    "num_file_creations",
    "num_shells",
    "num_access_files",
    "num_outbound_cmds",
    "is_host_login",
    "is_guest_login",
    "count",
    "srv_count",
    "serror_rate",
    "srv_serror_rate",
    "rerror_rate",
    "srv_rerror_rate",
    "same_srv_rate",
    "diff_srv_rate",
    "srv_diff_host_rate",
    "dst_host_count",
    "dst_host_srv_count",
    "dst_host_same_srv_rate",
    "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate",
    "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate",
    "dst_host_srv_serror_rate",
    "dst_host_rerror_rate",
    "dst_host_srv_rerror_rate",
    "protocol_type",
    "service",
    "flag"
]


class IDSModel:
    def __init__(self):
        self.model = joblib.load(MODEL_PATH)
        self.label_encoder = joblib.load(MODEL_DIR / "label_encoder.joblib")

    def predict(self, payload: dict) -> str:
        df = pd.DataFrame([payload])
        df = df[FEATURE_COLUMNS]
        prediction_encoded = self.model.predict(df)[0]
        prediction_label = self.label_encoder.inverse_transform([prediction_encoded])[0]
        return prediction_label


# singleton model instance
ids_model = IDSModel()