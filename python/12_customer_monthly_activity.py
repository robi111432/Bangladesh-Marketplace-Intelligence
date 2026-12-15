import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

customer_months = {}

print("Analysing monthly customer activity...")

for chunk in pd.read_csv(
    file_path,
    usecols=["user_id", "timestamp"],
    chunksize=500_000
):
    chunk["timestamp"] = pd.to_datetime(chunk["timestamp"])

    chunk["month"] = chunk["timestamp"].dt.to_period("M")

    grouped = chunk.groupby("user_id")["month"].agg(set)

    for user_id, months in grouped.items():
        if user_id not in customer_months:
            customer_months[user_id] = set()

        customer_months[user_id].update(months)

activity = pd.Series({
    user_id: len(months)
    for user_id, months in customer_months.items()
})

print("\nCUSTOMER MONTHLY ACTIVITY")
print("--------------------------------")
print("Unique customers:", len(activity))
print("Minimum active months:", activity.min())
print("Maximum active months:", activity.max())
print("Average active months:", round(activity.mean(), 2))
print("Customers active in only 1 month:", (activity == 1).sum())
print("Customers active in 2+ months:", (activity >= 2).sum())
print("Customers active in 6+ months:", (activity >= 6).sum())
print("Customers active in 12 months:", (activity == 12).sum())

print("\nAnalysis completed.")
