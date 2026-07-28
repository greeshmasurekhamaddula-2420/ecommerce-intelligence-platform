import streamlit as st
from src.predictor import predict
from src.dashboard_utils import show_dashboard
from datetime import datetime
from src.kpi import get_kpis
st.set_page_config(
    page_title="E-Commerce Intelligence Platform",
    page_icon="📦",
    layout="wide"
)

# ===========================
# Sidebar
# ===========================

st.sidebar.title("📦 Navigation")
page = st.sidebar.radio(
    "📂 Navigation",
    [
        "🏠 Dashboard",
        "📊 Analytics",
        "🤖 Late Delivery Prediction",
        "ℹ️ About Project"
    ]
)
# ===========================
# Main Page
# ===========================

if page == "🤖 Late Delivery Prediction":

    st.title("📦 Late Delivery Prediction")

    st.write(
        "Enter the order details below to predict whether the delivery is likely to be delayed."
    )

    col1, col2 = st.columns(2)
    with col1:

        total_items = st.number_input(
        "Total Items",
        min_value=1,
        value=1
    )

        total_unique_products = st.number_input(
        "Unique Products",
        min_value=1,
        value=1
    )

        total_product_value = st.number_input(
        "Total Product Value (₹)",
        min_value=0.0,
        value=100.0
    )

        total_freight = st.number_input(
        "Freight Cost (₹)",
        min_value=0.0,
        value=20.0
    )

        avg_product_weight = st.number_input(
        "Average Product Weight (g)",
        min_value=1,
        value=500
    )

        customer_zip_code_prefix = st.number_input(
        "Customer ZIP Prefix",
        min_value=1000,
        value=12345
    )

        customer_state = st.selectbox(
        "Customer State",
        [
            "SP","RJ","MG","RS","PR","SC","BA","GO","DF",
            "ES","PE","CE","PA","MT","MS","PB","RN",
            "MA","SE","AL","PI","RO","TO","AM","AP","RR"
        ]
    )
    with col2:

        total_unique_sellers = st.number_input(
        "Number of Sellers",
        min_value=1,
        value=1
    )

        unique_categories = st.number_input(
        "Number of Categories",
        min_value=1,
        value=1
    )

        payment_record_count = st.number_input(
        "Payment Records",
        min_value=1,
        value=1
    )

        payment_type_count = st.number_input(
        "Payment Types",
        min_value=1,
        value=1
    )

        purchase_year = st.selectbox(
        "Purchase Year",
        [2016, 2017, 2018]
    )

        purchase_month = st.slider(
        "Purchase Month",
        1,
        12,
        6
    )

        purchase_day = st.slider(
        "Purchase Day",
        1,
        31,
        15
    )

        purchase_day_of_week = st.slider(
        "Day of Week",
        0,
        6,
        2
    )

        purchase_hour = st.slider(
        "Purchase Hour",
        0,
        23,
        12
    )
        if st.button("Predict Delivery Status"):
            input_data = {

            "total_items": total_items,

    "total_unique_products": total_unique_products,

    "total_product_value": total_product_value,

    "avg_product_price": total_product_value / total_unique_products,

    "total_freight": total_freight,

    "total_weight": avg_product_weight * total_items,

    "avg_product_weight": avg_product_weight,

    "unique_categories": unique_categories,

    "unique_seller_states": 1,

    "unique_seller_cities": total_unique_sellers,

    "total_unique_sellers": total_unique_sellers,

    "total_payment_value": total_product_value + total_freight,

    "payment_record_count": payment_record_count,

    "payment_type_count": payment_type_count,

    "customer_zip_code_prefix": customer_zip_code_prefix,

    "purchase_year": purchase_year,

    "purchase_month": purchase_month,

    "purchase_day": purchase_day,

    "purchase_day_of_week": purchase_day_of_week,

    "purchase_hour": purchase_hour,

    "customer_state": customer_state,
}
            prediction, probability = predict(input_data)
            st.divider()

            st.subheader("Prediction Results")

            col1, col2 = st.columns(2)

            with col1:

                if prediction == 1:
                     st.error("🚚 Late Delivery Predicted")
                else:
                     st.success("✅ On-Time Delivery Predicted")

            with col2:

                st.metric(
                "Late Delivery Probability",
                f"{probability*100:.2f}%"
                    )
            st.write("### Risk Level")
            st.progress(float(probability))

# ----------------------------
# Risk Level
# ----------------------------

            if probability < 0.30:
                st.success("🟢 Low Risk")
            elif probability < 0.70:
                st.warning("🟡 Medium Risk")
            else:
                st.error("🔴 High Risk")

# ----------------------------
# Business Recommendation
# ----------------------------

            st.write("### Recommendation")

            if prediction == 1:
                st.info("""
Consider prioritizing this order.

Possible actions:
- Assign faster courier
- Improve seller handling
- Monitor shipment closely
""")
            else:
                st.success("""
Delivery appears to be on schedule.

Normal shipping process is sufficient.
""")
elif page == "ℹ️ About Project":

    st.title("ℹ️ About the Project")

    st.markdown("""
## E-Commerce Intelligence Platform

The E-Commerce Intelligence Platform is an end-to-end data analytics and
machine learning application developed using the Brazilian Olist
E-Commerce dataset.

The project helps businesses monitor sales performance,
analyze customer behavior, evaluate seller performance,
identify delivery risks, and predict late deliveries using
machine learning.

It combines business intelligence and predictive analytics
into a single interactive dashboard.
""")
    st.subheader("🎯 Objectives")

    st.markdown("""
- Analyze e-commerce sales performance
- Understand customer purchasing behavior
- Evaluate seller performance
- Monitor logistics efficiency
- Predict late deliveries using Machine Learning
- Support business decision making
""")
    st.subheader("🛠 Technology Stack")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
**Programming**
- Python

**Libraries**
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
""")

    with col2:

        st.markdown("""
**Machine Learning**
- Random Forest
- Feature Engineering
- Data Preprocessing

**Dataset**
- Olist Brazilian E-Commerce Dataset
""")
    st.subheader("✨ Features")

    st.markdown("""
✅ Executive Dashboard

✅ Business KPIs

✅ Revenue Analysis

✅ Customer Analysis

✅ Product Analysis

✅ Seller Analysis

✅ Logistics Analysis

✅ RFM Analysis

✅ Late Delivery Prediction
""")
    st.subheader("🔄 Workflow")

    st.markdown("""
Data Collection

⬇

Data Cleaning

⬇

Feature Engineering

⬇

Exploratory Data Analysis

⬇

Machine Learning

⬇

Business Dashboard

⬇

Deployment
""")
    st.divider()

    st.caption(
    "Developed as an end-to-end Data Science portfolio project using the Olist Brazilian E-Commerce dataset."
)
elif page == "📊 Analytics":

    st.title("📊 Business Analytics")

    analysis = st.radio(
        "Choose Analysis",
        [
            "Revenue",
            "Customer",
            "Product",
            "Seller",
            "Logistics",
            "RFM"
        ],
        horizontal=True
    )

    folder_map = {
        "Revenue": "revenue",
        "Customer": "customer_charts",
        "Product": "product_charts",
        "Seller": "seller_charts",
        "Logistics": "logistics_charts",
        "RFM": "rfm_charts"
    }

    show_dashboard(folder_map[analysis])
elif page == "🏠 Dashboard":

    st.title("📈 Executive Dashboard")
    kpi = get_kpis()
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Revenue", f"${kpi['revenue']:,.0f}")
    with col2:
        st.metric("Orders", f"{kpi['orders']:,}")

    with col3:
        st.metric("Customers", f"{kpi['customers']:,}")

    with col4:
        st.metric("Sellers", f"{kpi['sellers']:,}")

    st.divider()

    col5, col6, col7 = st.columns(3)

    with col5:
        st.metric("Average Rating", f"{kpi['rating']:.2f} ⭐")

    with col6:
        st.metric("On-Time Delivery", f"{kpi['on_time']:.1f}%")

    with col7:
        st.metric("Product Categories", f"{kpi['categories']}")
    st.divider()

    st.subheader("📈 Revenue Trend")

    st.image(
    "dashboard/revenue/revenue_trend.png",
    use_container_width=True
    )

    st.divider()

    st.subheader("🏆 Top Revenue Categories")

    st.image(
    "dashboard/revenue/top_categories_revenue.png",
    use_container_width=True
    )

    st.divider()

    st.subheader("📌 Executive Summary")

    st.success("""
### Business Highlights

• Total Revenue generated: **$15.88 Million**

• Successfully completed **99,441 orders**

• Served **96,096 unique customers**

• Products sold by **2,970 sellers**

• Average customer rating: **4.08 / 5**

• On-Time Delivery Rate: **91.8%**

This dashboard provides detailed insights into sales performance,
customer behavior, seller performance, logistics efficiency,
and machine learning based late delivery prediction.
""")
    st.divider()

    st.caption(
    f"Dashboard last refreshed: {datetime.now().strftime('%d %b %Y, %I:%M %p')}"
    )