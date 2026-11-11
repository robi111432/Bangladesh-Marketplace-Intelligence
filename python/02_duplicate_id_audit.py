import pandas as pd

file_path = r"C:\Users\ROBI\Downloads\Job\Project 1-Bangladesh_Marketplace_Intelligence\data\raw\transactions\extracted\transactions_10M.csv"

print("Reading transaction IDs...")

ids = pd.read_csv(
    file_path,
    usecols=["transaction_id"]
)

total_rows = len(ids)
unique_ids = ids["transaction_id"].nunique()
duplicate_rows = ids["transaction_id"].duplicated().sum()

print("\nDUPLICATE ID AUDIT")
print("-------------------------")
print("Total records:", f"{total_rows:,}")
print("Unique transaction IDs:", f"{unique_ids:,}")
print("Duplicate occurrences:", f"{duplicate_rows:,}")

if duplicate_rows == 0:
    print("Result: No duplicate transaction IDs detected.")
else:
    print("Result: Duplicate transaction IDs detected.")

print("\nAudit completed.")
