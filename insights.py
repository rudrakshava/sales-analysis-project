import pandas as pd

df = pd.read_csv('train.csv')

print("=" * 50)
print("   AI BUSINESS INSIGHTS REPORT")
print("=" * 50)

# Total Sales
total_sales = df['Sales'].sum()
print(f"\n Total Sales: ${round(total_sales, 2)}")

# Best Category
best_cat = df.groupby('Category')['Sales'].sum().idxmax()
print(f" Best Category: {best_cat}")

# Best Region
best_region = df.groupby('Region')['Sales'].sum().idxmax()
print(f" Best Region: {best_region}")

# Best Month
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Month'] = df['Order Date'].dt.month_name()
best_month = df.groupby('Month')['Sales'].sum().idxmax()
print(f" Best Sales Month: {best_month}")

# Best Customer Segment
best_segment = df.groupby('Segment')['Sales'].sum().idxmax()
print(f" Best Segment: {best_segment}")

# Top Product
top_product = df.groupby('Product Name')['Sales'].sum().idxmax()
print(f" Top Product: {top_product}")

print("\n" + "=" * 50)
print(" RECOMMENDATIONS:")
print("=" * 50)
print(f" Focus more on {best_cat} category")
print(f" Invest more in {best_region} region")
print(f" Prepare stock before {best_month}")
print(f" Target {best_segment} customers more")
print("=" * 50)