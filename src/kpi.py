import pandas as pd
from pathlib import Path
from src.config import RAW_DATA_DIR
import streamlit as st
DATA_PATH = RAW_DATA_DIR

@st.cache_data
def load_data():
    orders = pd.read_csv(DATA_PATH / "olist_orders_dataset.csv")
    customers = pd.read_csv(DATA_PATH / "olist_customers_dataset.csv")
    sellers = pd.read_csv(DATA_PATH / "olist_sellers_dataset.csv")
    payments = pd.read_csv(DATA_PATH / "olist_order_payments_dataset.csv")
    reviews = pd.read_csv(DATA_PATH / "olist_order_reviews_dataset.csv")
    products = pd.read_csv(DATA_PATH / "olist_products_dataset.csv")

    return (
        orders,
        customers,
        sellers,
        payments,
        reviews,
        products,
    )


def get_kpis():

    (
        orders,
        customers,
        sellers,
        payments,
        reviews,
        products,
    ) = load_data()

    total_revenue = payments["payment_value"].sum()

    total_orders = orders["order_id"].nunique()

    total_customers = customers["customer_unique_id"].nunique()

    total_sellers = sellers["seller_id"].nunique()

    avg_rating = reviews["review_score"].mean()

    on_time = (
        orders["order_delivered_customer_date"]
        <= orders["order_estimated_delivery_date"]
    ).mean() * 100

    categories = products["product_category_name"].nunique()

    return {
        "revenue": total_revenue,
        "orders": total_orders,
        "customers": total_customers,
        "sellers": total_sellers,
        "rating": avg_rating,
        "on_time": on_time,
        "categories": categories,
    }