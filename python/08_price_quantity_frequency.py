import pandas as pd

file_path = r"C:\Users\ROBI\Downloads\Job\Project 1-Bangladesh_Marketplace_Intelligence\data\raw\transactions\extracted\transactions_10M.csv"

price_counts = {}
quantity_counts = {}

print("Starting frequency analysis...")

for chunk in pd.read_csv(
    file_path,
    usecols=["price", "quantity"],
    chunksize=500_000
):
    p = chunk["price"].value_counts()
    q = chunk["quantity"].value_counts()

    for value, count in p.items():
        price_counts[value] = price_counts.get(value, 0) + count

    for value, count in q.items():
        quantity_counts[value] = quantity_counts.get(value, 0) + count

print("\nPRICE FREQUENCY")
print("-------------------------")

for value in sorted(price_counts):
    print(value, ":", price_counts[value])

print("\nQUANTITY FREQUENCY")
print("-------------------------")

for value in sorted(quantity_counts):
    print(value, ":", quantity_counts[value])

print("\nFrequency analysis completed.")