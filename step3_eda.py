import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set clean visual style
sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 150

# 1. Load cleaned dataset
df = pd.read_csv("data/cleaned_transactions.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# Print key KPIs
total_revenue = df["Total_Price"].sum()
total_txns = df["Transaction_ID"].nunique()
avg_basket_value = total_revenue / total_txns
avg_items_per_txn = df.groupby("Transaction_ID")["Item"].count().mean()

print("=== KEY BUSINESS METRICS ===")
print(f"Total Revenue: INR {total_revenue:,.2f}")
print(f"Total Transactions: {total_txns}")
print(f"Average Basket Value: INR {avg_basket_value:,.2f}")
print(f"Average Items per Basket: {avg_items_per_txn:.2f}\n")

# --- CHART 1: Top 10 Most Frequently Purchased Items ---
top_items = df["Item"].value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_items.values, y=top_items.index, palette="viridis")
plt.title("Top 10 Most Frequently Purchased Items", fontsize=14, fontweight="bold")
plt.xlabel("Number of Transactions")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("outputs/charts/01_top_selling_items.png")
plt.close()

# --- CHART 2: Monthly Revenue Trend ---
monthly_rev = df.groupby("Month")["Total_Price"].sum().reset_index()

plt.figure(figsize=(10, 5))
sns.lineplot(data=monthly_rev, x="Month", y="Total_Price", marker="o", linewidth=2.5, color="#2E86AB")
plt.title("Monthly Revenue Trend (2026)", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Revenue (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/charts/02_monthly_revenue_trend.png")
plt.close()

# --- CHART 3: Basket Size Distribution ---
basket_sizes = df.groupby("Transaction_ID")["Item"].count()

plt.figure(figsize=(8, 5))
sns.countplot(x=basket_sizes, palette="magma")
plt.title("Distribution of Basket Size (Items per Transaction)", fontsize=14, fontweight="bold")
plt.xlabel("Number of Items in Basket")
plt.ylabel("Number of Transactions")
plt.tight_layout()
plt.savefig("outputs/charts/03_basket_size_distribution.png")
plt.close()

# --- CHART 4: Revenue by City ---
city_rev = df.groupby("City")["Total_Price"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(x=city_rev.index, y=city_rev.values, palette="crest")
plt.title("Total Revenue by City", fontsize=14, fontweight="bold")
plt.xlabel("City")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig("outputs/charts/04_revenue_by_city.png")
plt.close()

print("All 4 EDA charts saved successfully in: outputs/charts/")