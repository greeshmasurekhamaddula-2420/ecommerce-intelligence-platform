import joblib
import pandas as pd

model = joblib.load("models/late_delivery_prediction_model.pkl")

importance = pd.DataFrame({
    "Feature": model.feature_names_in_,
    "Importance": model.feature_importances_
})

print(importance.sort_values("Importance", ascending=False).head(20))