import pandas as pd

# 1. Load raw dataset
raw_path = "data/retail_transactions.csv"
df = pd.read_csv(raw_path)

print("=== RAW DATASET SUMMARY ===")
print(f"Total rows: {len(df)}")
print(f"Missing values per column:\n{df.isnull().sum()}")
print(f"Duplicate rows: {df.duplicated().sum()}\n")

# 2. Drop rows with missing Item or Transaction_ID
df = df.dropna(subset=["Transaction_ID", "Item"]).copy()

# 3. Strip leading/trailing whitespace from text columns
text_cols = ["Transaction_ID", "Customer_ID", "Item", "City", "Payment_Method"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()

# 4. Remove exact duplicate rows
df = df.drop_duplicates().reset_index(drop=True)

# 5. Convert Date to datetime and validate numeric columns
df["Date"] = pd.to_datetime(df["Date"])
df = df[(df["Quantity"] > 0) & (df["Unit_Price"] > 0)]
df["Total_Price"] = df["Quantity"] * df["Unit_Price"]

# 6. Save cleaned dataset
clean_path = "data/cleaned_transactions.csv"
df.to_csv(clean_path, index=False)

print("=== CLEANED DATASET SUMMARY ===")
print(f"Cleaned rows: {len(df)}")
print(f"Unique transactions: {df['Transaction_ID'].nunique()}")
print(f"Unique items: {df['Item'].nunique()}")
print(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}")
print(f"\nCleaned dataset saved to: {clean_path}")