import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cleaned_churn.csv")

# 1. Overall churn rate
plt.figure(figsize=(5,4))
df['Churn'].value_counts().plot(kind='bar')
plt.title("Churn Distribution (0=No, 1=Yes)")
plt.savefig("churn_distribution.png")
plt.close()

# 2. Churn by contract type
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Contract', hue='Churn')
plt.title("Churn by Contract Type")
plt.savefig("churn_by_contract.png")
plt.close()

# 3. Monthly charges vs churn
plt.figure(figsize=(6,4))
sns.boxplot(data=df, x='Churn', y='MonthlyCharges')
plt.title("Monthly Charges vs Churn")
plt.savefig("charges_vs_churn.png")
plt.close()

print("Charts saved as PNG files in your folder!")