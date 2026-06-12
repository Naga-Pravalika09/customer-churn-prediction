# Customer Churn Prediction & Analysis

## Overview
Analyzed a telecom dataset of 7,043 customers to identify churn drivers and built a machine learning model to predict customer churn.

## Tools
Python, Pandas, Matplotlib, Seaborn, Scikit-learn (Random Forest)

## Key Insights
- Overall churn rate: ~27%
- Month-to-month contract customers churn significantly more than 1-year/2-year contract customers
- Customers with higher monthly charges are more likely to churn
- Top predictive features: TotalCharges, MonthlyCharges, tenure, Contract type, PaymentMethod

## Model Performance
- Accuracy: 79.5%
- Precision (churn class): 0.66, Recall: 0.47
- Imbalanced classes affect recall on churners — future work could apply SMOTE or class weighting

## Business Recommendation
Target month-to-month, high-paying, low-tenure customers with retention offers (discounts, contract incentives) to reduce churn.

## How to Run
1. pip install pandas numpy matplotlib seaborn scikit-learn
2. python 01_explore.py
3. python 02_clean.py
4. python 03_visualize.py
5. python 04_model.py