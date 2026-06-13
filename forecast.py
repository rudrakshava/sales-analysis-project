import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('train.csv')

# Convert date and extract month/year
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Month'] = df['Order Date'].dt.to_period('M')

# Monthly sales
monthly_sales = df.groupby('Month')['Sales'].sum().reset_index()
monthly_sales['Month_Num'] = range(len(monthly_sales))

# Train AI model
X = monthly_sales[['Month_Num']]
y = monthly_sales['Sales']

model = LinearRegression()
model.fit(X, y)

# Predict next 6 months
future_months = pd.DataFrame({'Month_Num': range(len(monthly_sales), len(monthly_sales)+6)})
predictions = model.predict(future_months)

# Plot
plt.figure(figsize=(12,6))
plt.plot(monthly_sales['Month_Num'], monthly_sales['Sales'], label='Actual Sales', color='blue')
plt.plot(future_months['Month_Num'], predictions, label='AI Forecast', color='red', linestyle='--')
plt.title('Sales Forecast using AI (Linear Regression)')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.legend()
plt.savefig('sales_forecast.png')
plt.show()
print("Forecast saved as sales_forecast.png!")
print("\nNext 6 months predicted sales:")
for i, pred in enumerate(predictions):
    print(f"Month {i+1}: ${round(pred, 2)}")