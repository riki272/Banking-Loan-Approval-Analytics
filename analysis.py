import pandas as pd

df = pd.read_csv('loan_data.csv')

print("Loan Approval Count:")
print(df['loan_status'].value_counts())

print("\nAverage Credit Score by Loan Status:")
print(df.groupby('loan_status')['credit_score'].mean())
