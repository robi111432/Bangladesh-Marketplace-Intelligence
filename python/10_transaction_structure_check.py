import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

total_rows = 0
first_id = None
last_id = None
sequential = True

print("Checking transaction structure...")

for chunk in pd.read_csv(
    file_path,
    usecols=["transaction_id", "user_id", "product_id", "timestamp"],
    chunksize=500_000
):
    ids = chunk["transaction_id"]

    if first_id is None:
        first_id = ids.iloc[0]

    if last_id is not None and ids.iloc[0] != last_id + 1:
        sequential = False

    if not (ids.diff().dropna() == 1).all():
        sequential = False

    last_id = ids.iloc[-1]
    total_rows += len(chunk)

print("\nTRANSACTION STRUCTURE")
print("-----------------------------")
print("Total rows:", total_rows)
print("First transaction ID:", first_id)
print("Last transaction ID:", last_id)
print("IDs sequential without gaps:", sequential)

print("\nCheck completed.")
