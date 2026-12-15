import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

unique_customers = set()
unique_products = set()

total_quantity = 0
total_rows = 0

print("Starting customer and product profiling...")

for chunk in pd.read_csv(
    file_path,
    usecols=["user_id", "product_id", "quantity"],
    chunksize=500_000
):
    total_rows += len(chunk)

    unique_customers.update(chunk["user_id"].unique())
    unique_products.update(chunk["product_id"].unique())

    total_quantity += chunk["quantity"].sum()

print("\nCUSTOMER AND PRODUCT PROFILE")
print("------------------------------")
print("Total transactions:", f"{total_rows:,}")
print("Unique customers:", f"{len(unique_customers):,}")
print("Unique products:", f"{len(unique_products):,}")
print("Total units sold:", f"{total_quantity:,}")
print("Average quantity per record:", round(total_quantity / total_rows, 2))

print("\nProfiling completed.")
