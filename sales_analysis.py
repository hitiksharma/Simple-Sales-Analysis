import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("data/sales_data.csv")

# 2. Basic data overview
print("First 5 rows:")
print(df.head(), "\n")

print("Data info:")
print(df.info(), "\n")

print("Summary statistics:")
print(df.describe(), "\n")

# 3. Create a revenue column
df["revenue"] = df["units_sold"] * df["unit_price"]

print("Data with revenue column:")
print(df.head(), "\n")

# 4. Total revenue by region
revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
print("Total revenue by region:")
print(revenue_by_region, "\n")

# 5. Total units sold by product
units_by_product = df.groupby("product")["units_sold"].sum().reset_index()
print("Total units sold by product:")
print(units_by_product, "\n")

# 6. Revenue over time
df["date"] = pd.to_datetime(df["date"])
revenue_over_time = df.groupby("date")["revenue"].sum().reset_index()
print("Revenue over time:")
print(revenue_over_time, "\n")

# 7. Visualization: revenue by region
plt.figure()
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("revenue_by_region.png")  # save figure
# plt.show()  # uncomment if running locally

# 8. Visualization: units sold by product
plt.figure()
plt.bar(units_by_product["product"], units_by_product["units_sold"])
plt.title("Total Units Sold by Product")
plt.xlabel("Product")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("units_by_product.png")
# plt.show()

# 9. Visualization: revenue over time
plt.figure()
plt.plot(revenue_over_time["date"], revenue_over_time["revenue"], marker="o")
plt.title("Revenue Over Time")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("revenue_over_time.png")
# plt.show()

print("Analysis complete. Plots saved as PNG files in the project folder.")
