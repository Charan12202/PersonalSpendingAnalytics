import pandas as pd


INPUT_FILE = "data/transactions.csv"
OUTPUT_FILE = "data/cleaned_transactions.csv"


df = pd.read_csv(INPUT_FILE)

print(f"Original rows: {len(df)}")


# 1. Check for missing values
print("\nMissing values:")
print(df.isnull().sum())


# 2. Check for duplicate transaction IDs
duplicates = df["transaction_id"].duplicated().sum()

print(f"\nDuplicate transaction IDs: {duplicates}")


# 3. Convert transaction dates
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

invalid_dates = df["transaction_date"].isnull().sum()

print(f"Invalid dates: {invalid_dates}")


# 4. Check for invalid amounts
invalid_amounts = (df["amount"] <= 0).sum()

print(f"Invalid amounts: {invalid_amounts}")


# 5. Check categories
valid_categories = {
    "Groceries",
    "Dining",
    "Gas",
    "Transportation",
    "Shopping",
    "Subscriptions",
    "Entertainment",
    "Utilities",
    "Healthcare",
    "Travel",
}

invalid_categories = (~df["category"].isin(valid_categories)).sum()

print(f"Invalid categories: {invalid_categories}")


# 6. Remove duplicates
df = df.drop_duplicates(
    subset=["transaction_id"]
)


# 7. Remove invalid rows
df = df.dropna(
    subset=[
        "transaction_id",
        "transaction_date",
        "merchant",
        "category",
        "amount",
    ]
)

df = df[df["amount"] > 0]

df = df[df["category"].isin(valid_categories)]


# Save cleaned data
df.to_csv(
    OUTPUT_FILE,
    index=False
)


print(f"\nCleaned rows: {len(df)}")
print(f"Saved cleaned data to: {OUTPUT_FILE}")