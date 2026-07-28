from pathlib import Path

# Project root (ecommerce_intelligence)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
CLEANED_DATA_DIR = DATA_DIR / "cleaned"
MODELS_DIR = BASE_DIR / "models"
FEATURES_DIR = BASE_DIR / "features"
DASHBOARD_DIR = BASE_DIR / "dashboard"
MODEL_PATH = MODELS_DIR / "late_delivery_prediction_model.pkl"
ENCODER_PATH = MODELS_DIR / "encoder.pkl"
SCALER_PATH = MODELS_DIR / "scaler.pkl"
FEATURE_NAMES_PATH = MODELS_DIR / "feature_names.pkl"