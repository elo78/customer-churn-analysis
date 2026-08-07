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
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

features = ['tenure_months', 'monthly_charge', 'support_calls_last_90d', 'satisfaction_score']
X = df[features]
y = df['churned']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(class_weight='balanced')
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

