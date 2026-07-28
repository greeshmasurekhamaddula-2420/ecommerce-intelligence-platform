import pandas as pd
from src.model_loader import encoder, scaler, feature_names
NUM_COLS = [
    "total_items",
    "total_unique_products",
    "total_product_value",
    "avg_product_price",
    "avg_product_weight",
    "total_freight",
    "total_weight",
    "unique_categories",
    "unique_seller_states",
    "unique_seller_cities",
    "total_payment_value",
    "payment_type_count",
    "total_unique_sellers",
    "payment_record_count",
    "customer_zip_code_prefix",
    "purchase_year",
    "purchase_day_of_week",
    "purchase_month",
    "purchase_day",
    "purchase_hour"
]


def preprocess_input(df):
    """
    Preprocess user input exactly like the training data.
    """

    # One-Hot Encode customer_state
    encoded = encoder.transform(df[["customer_state"]])

    encoded_df = pd.DataFrame(
        encoded,
        columns=encoder.get_feature_names_out(["customer_state"]),
        index=df.index
    )

    # Remove original categorical column
    df = df.drop(columns=["customer_state"])

    # Join encoded columns
    df = df.join(encoded_df)

    # Scale numerical columns
    df[NUM_COLS] = scaler.transform(df[NUM_COLS])

    # Arrange columns in training order
    df = df.reindex(columns=feature_names, fill_value=0)

    return df