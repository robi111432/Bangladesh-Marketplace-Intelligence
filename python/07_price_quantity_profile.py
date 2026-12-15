import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

price_data = []
quantity_data = []

print("Starting price and quantity profiling...")

for chunk in pd.read_csv(
    file_path,
    usecols=["price", "quantity"],
    chunksize=500_000
):
    price_data.append(chunk["price"])
    quantity_data.append(chunk["quantity"])

prices = pd.concat(price_data)
quantities = pd.concat(quantity_data)

print("\nPRICE PROFILE")
print("-------------------------")
print("Minimum:", prices.min())
print("Maximum:", prices.max())
print("Mean:", round(prices.mean(), 2))
print("Median:", prices.median())
print("95th percentile:", prices.quantile(0.95))
print("99th percentile:", prices.quantile(0.99))

print("\nQUANTITY PROFILE")
print("-------------------------")
print("Minimum:", quantities.min())
print("Maximum:", quantities.max())
print("Mean:", round(quantities.mean(), 2))
print("Median:", quantities.median())
print("95th percentile:", quantities.quantile(0.95))
print("99th percentile:", quantities.quantile(0.99))

print("\nProfiling completed.")
