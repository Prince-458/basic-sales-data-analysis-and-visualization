import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO

# Sample CSV data as a string
data = """
Order Date,Product Name,Sales,Region
2023-01-05,Product A,100,East
2023-01-15,Product B,200,West
2023-02-10,Product A,150,East
2023-03-12,Product C,300,South
2023-03-15,Product B,100,West
2023-04-01,Product A,250,East
2023-04-15,Product C,200,South
"""

# Use StringIO to simulate reading from a file
df = pd.read_csv(StringIO(data))

# Preview data
print("Data preview:")
print(df.head())

# Check for missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# Convert 'Order Date' to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Set 'Order Date' as index for resampling
df.set_index('Order Date', inplace=True)

# Sales over time (monthly)
monthly_sales = df['Sales'].resample('M').sum()

plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title('Monthly Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.grid(True)
plt.tight_layout()
plt.show()

# Top products by total sales
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,4))
sns.barplot(x=top_products.values, y=top_products.index, palette="viridis")
plt.title('Total Sales by Product')
plt.xlabel('Sales')
plt.ylabel('Product')
plt.tight_layout()
plt.show()

# Sales by region
region_sales = df.groupby('Region')['Sales'].sum()

plt.figure(figsize=(6,6))
region_sales.plot(kind='pie', autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
plt.title('Sales Distribution by Region')
plt.ylabel('')
plt.tight_layout()
plt.show()
