import pandas as pd

file_path = r"C:\Users\ROBI\Downloads\Job\Project 1-Bangladesh_Marketplace_Intelligence\data\raw\transactions\extracted\transactions_10M.csv"

total_price = 0
total_price_times_quantity = 0
total_records = 0

print("Checking transaction value...")

for chunk in pd.read_csv(
    file_path,
    usecols=["price", "quantity"],
    chunksize=500_000
):
    total_price += chunk["price"].sum()

    total_price_times_quantity += (
        chunk["price"] * chunk["quantity"]
    ).sum()

    total_records += len(chunk)

print("\nTRANSACTION VALUE CHECK")
print("------------------------------")
print("Total records:", total_records)
print("Sum of price:", total_price)
print("Sum of price x quantity:", total_price_times_quantity)

print("\nAverage price per record:", round(total_price / total_records, 2))
print(
    "Average price x quantity per record:",
    round(total_price_times_quantity / total_records, 2)
)

print("\nCheck completed.")