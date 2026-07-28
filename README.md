# 🛒 E-Commerce Intelligence Platform

### End-to-End Machine Learning & Business Intelligence Platform for E-Commerce Analytics

An interactive analytics platform built using the **Olist Brazilian E-Commerce Dataset** that combines **Business Intelligence**, **Data Analytics**, and **Machine Learning** to transform raw e-commerce data into actionable business insights.

---

## 📖 Project Overview

The **E-Commerce Intelligence Platform** is an end-to-end data analytics and machine learning project designed to help businesses analyze their operational performance and make data-driven decisions.

The application integrates interactive dashboards, advanced analytics, and predictive machine learning into a single platform. It enables users to monitor key business metrics, analyze customer purchasing behavior, evaluate seller and product performance, monitor logistics efficiency, and estimate the probability of late deliveries.

This project demonstrates the complete Machine Learning lifecycle, including data preprocessing, feature engineering, exploratory data analysis, model training, evaluation, deployment, and interactive visualization.

---

# 🎯 Objectives

- Transform raw e-commerce data into actionable business insights.
- Analyze customer purchasing behavior.
- Monitor revenue and sales performance.
- Evaluate seller and product performance.
- Analyze logistics and delivery performance.
- Predict late deliveries using Machine Learning.
- Build a production-ready analytics application using Streamlit.

---

# ✨ Key Features

## 📊 Interactive Business Dashboard

- Total Revenue
- Total Orders
- Total Customers
- Total Sellers
- Average Order Value
- Revenue Trends
- Business KPIs

---

## 📈 Analytics Dashboard

### 👥 Customer Analytics

- Customer Distribution
- Customer Purchase Behavior
- Customer Geographic Analysis
- Customer Spending Insights

### 📦 Product Analytics

- Top Product Categories
- Product Revenue Analysis
- Product Sales Distribution
- Product Performance

### 🏪 Seller Analytics

- Top Sellers
- Seller Revenue
- Seller Performance Metrics
- Seller Distribution

### 🚚 Logistics Analytics

- Delivery Performance
- Freight Analysis
- Delivery Status
- Shipping Insights

---

## 🤖 Machine Learning Module

### Late Delivery Prediction

Predicts whether an order is likely to be delivered late using engineered customer, product, seller, payment, and logistics features.

### Prediction Output

- Delivery Prediction
- Late Delivery Probability
- Risk Level
- Business Recommendation

---

# ⚙️ Machine Learning Pipeline

## 1️⃣ Data Collection

The project uses the **Olist Brazilian E-Commerce Public Dataset**, which contains real-world e-commerce transaction data from Brazil.

The dataset includes:

- Customers
- Orders
- Order Items
- Payments
- Products
- Sellers
- Reviews
- Geolocation

---

## 2️⃣ Data Preprocessing

- Data Cleaning
- Missing Value Handling
- Duplicate Removal
- Data Type Conversion
- Data Validation

---

## 3️⃣ Feature Engineering

Created multiple business-oriented features including:

### Customer Features

- Customer State
- Customer ZIP Code

### Product Features

- Total Items
- Total Product Value
- Average Product Price
- Product Weight

### Seller Features

- Total Sellers
- Seller Cities
- Seller States

### Payment Features

- Total Payment Value
- Payment Records
- Payment Types

### Logistics Features

- Freight Cost
- Delivery Features

### Time Features

- Purchase Year
- Purchase Month
- Purchase Day
- Purchase Hour
- Day of Week
- Weekend Indicator

---

## 4️⃣ Model Training

The following Machine Learning models were evaluated:

- Logistic Regression
- Balanced Logistic Regression
- Decision Tree
- Tuned Decision Tree
- Random Forest
- Tuned Random Forest

---

## 🏆 Final Model

**Tuned Random Forest Classifier**

### Model Performance

| Metric | Score |
|---------|-------|
| Accuracy | 87.84% |
| Precision | 29.61% |
| Recall | 36.23% |
| F1 Score | 32.59% |
| ROC-AUC | 75.80% |

---

# 📊 Business Insights

The platform provides valuable insights including:

- Revenue Trends
- Customer Purchasing Patterns
- Product Category Performance
- Seller Performance
- Regional Analysis
- Delivery Performance
- Logistics Efficiency
- Late Delivery Risk

---

# 🛠️ Technology Stack

## Programming Language

- Python

## Data Processing

- Pandas
- NumPy

## Data Visualization

- Matplotlib
- Streamlit

## Machine Learning

- Scikit-learn
- Joblib

## Development Tools

- Git
- GitHub
- VS Code

---

# 📂 Project Structure

```
ecommerce_intelligence/
│
├── app.py
├── requirements.txt
├── README.md
│
├── dashboard/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│
├── models/
│
├── notebooks/
│
├── reports/
│
└── src/
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/ecommerce-intelligence-platform.git
```

Navigate to the project folder

```bash
cd ecommerce-intelligence-platform
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

# 💻 Application Pages

## 🏠 Dashboard

Provides an overview of business performance through KPIs and visualizations.

---

## 📈 Analytics

Detailed analysis of:

- Customers
- Products
- Sellers
- Revenue
- Logistics

---

## 🤖 Late Delivery Prediction

Interactive Machine Learning page that predicts delivery delays based on user inputs.

Outputs include:

- Prediction
- Probability
- Risk Level
- Business Recommendation

---

# 📸 Screenshots

## Dashboard

![DASHBOARD](assets/image-1.png)

---

## Analytics

![ANALYTICS](assets/image-2.png)

---

## Machine Learning Prediction

![LATE PREDICTION](assets/image-3.png)
![alt text](assets/image-4.png)

---

# 💡 Business Value

This platform helps businesses:

- Monitor overall performance.
- Understand customer behavior.
- Improve seller management.
- Optimize logistics.
- Identify delivery risks.
- Support strategic decision making through analytics.

---

# ⚠️ Disclaimer

The Late Delivery Prediction model is trained on historical e-commerce data. Predictions are probabilistic estimates intended to support business decisions and should not be interpreted as guaranteed outcomes.

---

# 🔮 Future Improvements

- Customer Segmentation
- Product Recommendation System
- Sales Forecasting
- Demand Forecasting
- Explainable AI (SHAP/LIME)
- Real-Time Dashboard
- User Authentication
- Role-Based Access Control

---

# 👨‍💻 Author

**Greeshma Surekha Maddula**

Artificial Intelligence & Data Science Student

Interested in:

- Data Analytics
- Machine Learning
- Business Intelligence
- Artificial Intelligence

---

# 🙏 Acknowledgements

Special thanks to the creators of the **Olist Brazilian E-Commerce Public Dataset** for providing a comprehensive real-world dataset for analytics and machine learning research.

---

# ⭐ Support

If you found this project helpful or interesting, please consider giving this repository a ⭐ on GitHub.

It motivates me to continue building more real-world Machine Learning and Data Analytics projects.