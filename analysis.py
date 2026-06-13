import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('train.csv')

# Set style
sns.set_style("whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Sales Analysis Dashboard', fontsize=16, fontweight='bold')

# Chart 1 - Sales by Category
category_sales = df.groupby('Category')['Sales'].sum()
axes[0,0].bar(category_sales.index, category_sales.values, color=['#2196F3','#4CAF50','#FF9800'])
axes[0,0].set_title('Sales by Category')
axes[0,0].set_ylabel('Total Sales')

# Chart 2 - Sales by Region
region_sales = df.groupby('Region')['Sales'].sum()
axes[0,1].pie(region_sales.values, labels=region_sales.index, autopct='%1.1f%%')
axes[0,1].set_title('Sales by Region')

# Chart 3 - Top 10 States
top_states = df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(10)
axes[1,0].barh(top_states.index, top_states.values, color='#9C27B0')
axes[1,0].set_title('Top 10 States by Sales')
axes[1,0].set_xlabel('Total Sales')

# Chart 4 - Sales by Segment
segment_sales = df.groupby('Segment')['Sales'].sum()
axes[1,1].bar(segment_sales.index, segment_sales.values, color=['#F44336','#00BCD4','#FFEB3B'])
axes[1,1].set_title('Sales by Customer Segment')
axes[1,1].set_ylabel('Total Sales')

plt.tight_layout()
plt.savefig('sales_dashboard.png')
plt.show()
print("Dashboard saved as sales_dashboard.png!")