from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

from config import NUMERICAL_FEATURES, CATEGORICAL_FEATURES


def build_preprocessor():
    num_pipeline = Pipeline(steps=[
        ("scaler", StandardScaler())
    ])

    cat_pipeline = Pipeline(steps=[
        ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
    ])

    return ColumnTransformer(
        transformers=[
            ("num", num_pipeline, NUMERICAL_FEATURES),
            ("cat", cat_pipeline, CATEGORICAL_FEATURES)
        ]
    )


def build_pipeline(model):
    return Pipeline(steps=[
        ("preprocessing", build_preprocessor()),
        ("model", model)
    ])
