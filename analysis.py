import pandas as pd
import matplotlib.pyplot as plt

# Load the sales data
df = pd.read_csv("data/sales.csv")

# Create a revenue column
df["revenue"] = df["units_sold"] * df["unit_price"]

# Business metrics
total_revenue = df["revenue"].sum()
top_product = df.groupby("product")["revenue"].sum().idxmax()
top_region = df.groupby("region")["revenue"].sum().idxmax()

print(f"Total Revenue Generated: ${total_revenue}")
print(f"Top Performing Product: {top_product}")
print(f"Top Performing Region: {top_region}")


# Monthly revenue trend
df["date"] = pd.to_datetime(df["date"])
monthly_revenue = df.groupby(df["date"].dt.to_period("M"))["revenue"].sum()

monthly_revenue.plot(
    kind="bar",
    title="Monthly Revenue Trend",
    ylabel="Revenue",
    xlabel="Month",
    rot=45
)

plt.tight_layout()
plt.show()

