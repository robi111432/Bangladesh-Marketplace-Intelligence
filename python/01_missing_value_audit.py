import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

chunk_size = 500_000

missing_counts = {}
total_rows = 0

print("Starting missing-value audit...")

for chunk in pd.read_csv(file_path, chunksize=chunk_size):

    total_rows += len(chunk)

    for column in chunk.columns:
        missing_counts[column] = (
            missing_counts.get(column, 0)
            + chunk[column].isna().sum()
        )

print("\nAUDIT RESULTS")
print("-------------------------")
print("Total records:", total_rows)

for column, count in missing_counts.items():
    percentage = (count / total_rows) * 100

    print(
        f"{column}: {count:,} missing "
        f"({percentage:.4f}%)"
    )

print("\nMissing-value audit completed.")
