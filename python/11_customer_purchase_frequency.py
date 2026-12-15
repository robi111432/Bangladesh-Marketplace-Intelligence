import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

customer_counts = {}

print("Analysing customer purchase frequency...")

for chunk in pd.read_csv(
    file_path,
    usecols=["user_id"],
    chunksize=500_000
):
    counts = chunk["user_id"].value_counts()

    for user_id, count in counts.items():
        customer_counts[user_id] = (
            customer_counts.get(user_id, 0) + count
        )

frequency = pd.Series(customer_counts)

print("\nCUSTOMER PURCHASE FREQUENCY")
print("--------------------------------")
print("Unique customers:", len(frequency))
print("Minimum records per customer:", frequency.min())
print("Maximum records per customer:", frequency.max())
print("Average records per customer:", round(frequency.mean(), 2))
print("Median records per customer:", frequency.median())
print("Customers with only 1 record:", (frequency == 1).sum())
print("Customers with more than 1 record:", (frequency > 1).sum())
print("Customers with 10 or more records:", (frequency >= 10).sum())

print("\nAnalysis completed.")
