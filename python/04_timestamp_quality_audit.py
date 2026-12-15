import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

print("Starting timestamp audit...")

total_rows = 0
invalid_dates = 0
outside_2023 = 0
earliest_date = None
latest_date = None

for chunk in pd.read_csv(
    file_path,
    usecols=["timestamp"],
    chunksize=500_000
):
    total_rows += len(chunk)

    dates = pd.to_datetime(
        chunk["timestamp"],
        errors="coerce"
    )

    invalid_dates += dates.isna().sum()

    valid_dates = dates.dropna()

    if not valid_dates.empty:
        chunk_min = valid_dates.min()
        chunk_max = valid_dates.max()

        if earliest_date is None or chunk_min < earliest_date:
            earliest_date = chunk_min

        if latest_date is None or chunk_max > latest_date:
            latest_date = chunk_max

        outside_2023 += (
            (valid_dates.dt.year != 2023).sum()
        )

print("\nTIMESTAMP QUALITY AUDIT")
print("-------------------------")
print("Total records:", f"{total_rows:,}")
print("Invalid timestamps:", f"{invalid_dates:,}")
print("Outside 2023:", f"{outside_2023:,}")
print("Earliest timestamp:", earliest_date)
print("Latest timestamp:", latest_date)

print("\nAudit completed.")
