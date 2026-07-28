import pandas as pd

from src.preprocessing import preprocess_input
from src.model_loader import model
from src.model_loader import encoder, scaler, feature_names
def predict(input_data):
    df = pd.DataFrame([input_data])

    processed_df = preprocess_input(df)

    prediction = model.predict(processed_df)[0]
    probability = model.predict_proba(processed_df)[0][1]

    return prediction, probability