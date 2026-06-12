import pandas as pd

df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

# TotalCharges is stored as text with some blank spaces - fix it
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)

# Drop customerID - not useful for prediction
df.drop('customerID', axis=1, inplace=True)

# Convert target to 0/1
df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})

# Save cleaned data
df.to_csv("cleaned_churn.csv", index=False)
print("Cleaned data saved. Shape:", df.shape)