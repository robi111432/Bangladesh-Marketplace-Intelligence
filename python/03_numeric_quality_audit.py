import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

print("Starting numeric data-quality audit...")

invalid_quantity = 0
invalid_price = 0
invalid_numeric = 0
total_rows = 0

for chunk in pd.read_csv(
    file_path,
    usecols=["quantity", "price"],
    chunksize=500_000
):
    total_rows += len(chunk)

    quantity = pd.to_numeric(chunk["quantity"], errors="coerce")
    price = pd.to_numeric(chunk["price"], errors="coerce")

    invalid_numeric += (
        quantity.isna() | price.isna()
    ).sum()

    invalid_quantity += (quantity <= 0).sum()
    invalid_price += (price <= 0).sum()

print("\nNUMERIC QUALITY AUDIT")
print("-------------------------")
print("Total records:", f"{total_rows:,}")
print("Invalid numeric values:", f"{invalid_numeric:,}")
print("Zero or negative quantities:", f"{invalid_quantity:,}")
print("Zero or negative prices:", f"{invalid_price:,}")

print("\nAudit completed.")
