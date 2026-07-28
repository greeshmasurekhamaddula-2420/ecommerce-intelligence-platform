import joblib

from src.config import (
    MODEL_PATH,
    ENCODER_PATH,
    SCALER_PATH,
    FEATURE_NAMES_PATH,
)

# Load trained artifacts
model = joblib.load(MODEL_PATH)
encoder = joblib.load(ENCODER_PATH)
scaler = joblib.load(SCALER_PATH)
feature_names = joblib.load(FEATURE_NAMES_PATH)