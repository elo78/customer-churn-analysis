import pandas as pd

df = pd.read_csv("customer_data.csv")

print(df.shape)
print(df.head())
print(df.info())
print(df.describe())
print(df.groupby('plan')['churned'].mean())
print(df.groupby('signup_channel')['churned'].mean())
print(df.groupby('churned')[['tenure_months', 'satisfaction_score', 'support_calls_last_90d']].mean())
import matplotlib.pyplot as plt

churn_by_plan = df.groupby('plan')['churned'].mean()

plt.bar(churn_by_plan.index, churn_by_plan.values, color='steelblue')
plt.title('Churn Rate by Plan')
plt.xlabel('Plan')
plt.ylabel('Churn Rate')
plt.savefig('churn_by_plan.png')
plt.show()