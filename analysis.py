import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv("sales_data.csv")

# Show first rows
print("Dataset Preview:")
print(data.head())

# Create revenue column
data["revenue"] = data["quantity"] * data["price"]

# Total revenue
total_revenue = data["revenue"].sum()
print("\nTotal Revenue:", total_revenue)

# Revenue by product
product_sales = data.groupby("product")["revenue"].sum()
print("\nRevenue by Product:")
print(product_sales)

# Revenue by region
region_sales = data.groupby("region")["revenue"].sum()
print("\nRevenue by Region:")
print(region_sales)

# Plot chart
product_sales.plot(kind="bar", title="Revenue by Product")

plt.ylabel("Revenue")
plt.xlabel("Product")
plt.tight_layout()

plt.savefig("product_sales_chart.png")

plt.show()