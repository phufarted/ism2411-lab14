import pandas as pd

# Load original dataset
df = pd.read_csv("data/messy_sales.csv")

print("Original rows:", len(df))

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Remove duplicate rows
df = df.drop_duplicates()

# Clean text columns
for col in ["order_id", "product_category", "region", "customer_id"]:
    df[col] = df[col].astype("string").str.strip()

df["region"] = df["region"].str.title()
df["product_category"] = df["product_category"].str.title()

# Convert order dates
df["order_date"] = pd.to_datetime(
    df["order_date"], format="mixed", errors="coerce"
)

# Clean unit prices
df["unit_price"] = (
    df["unit_price"].astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

df["unit_price"] = pd.to_numeric(
    df["unit_price"], errors="coerce"
)

# Clean quantities
df["quantity_sold"] = pd.to_numeric(
    df["quantity_sold"], errors="coerce"
)

# Remove rows with missing essential values
df = df.dropna(subset=[
    "order_id",
    "order_date",
    "region",
    "unit_price",
    "quantity_sold"
])

# Remove invalid prices and quantities
df = df[
    (df["unit_price"] >= 0) &
    (df["quantity_sold"] > 0)
].copy()

# Calculate revenue
df["revenue"] = df["unit_price"] * df["quantity_sold"]
df["revenue"] = df["revenue"].round(2)

# Save cleaned dataset
df.to_csv("data/clean_sales.csv", index=False)

print("Cleaned rows:", len(df))
print(df.head())
print("Successfully created clean_sales.csv")