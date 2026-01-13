##This is only q template, add correct
#configuration AFTER expirementing

# src/pipeline.py

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

from src.config import NUMERICAL_FEATURES, CATEGORICAL_FEATURES


def build_preprocessor():
    """Create preprocessing pipeline."""

    num_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    cat_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    return ColumnTransformer(
        transformers=[
            ("num", num_pipeline, NUMERICAL_FEATURES),
            ("cat", cat_pipeline, CATEGORICAL_FEATURES)
        ]
    )


def build_pipeline(model):
    """Create full modeling pipeline."""
    return Pipeline(steps=[
        ("preprocessing", build_preprocessor()),
        ("model", model)
    ])
