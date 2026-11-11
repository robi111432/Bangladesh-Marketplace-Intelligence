import pandas as pd

file_path = r"C:\Users\ROBI\Downloads\Job\Project 1-Bangladesh_Marketplace_Intelligence\data\raw\transactions\extracted\transactions_10M.csv"

monthly_data = {}

print("Starting monthly sales analysis...")

for chunk in pd.read_csv(
    file_path,
    usecols=["timestamp", "price", "quantity"],
    chunksize=500_000
):
    chunk["timestamp"] = pd.to_datetime(chunk["timestamp"])

    chunk["month"] = chunk["timestamp"].dt.to_period("M")

    chunk["gross_sales_value"] = (
        chunk["price"] * chunk["quantity"]
    )

    grouped = chunk.groupby("month").agg(
        records=("gross_sales_value", "count"),
        gross_sales=("gross_sales_value", "sum")
    )

    for month, row in grouped.iterrows():
        if month not in monthly_data:
            monthly_data[month] = {
                "records": 0,
                "gross_sales": 0
            }

        monthly_data[month]["records"] += int(row["records"])
        monthly_data[month]["gross_sales"] += int(row["gross_sales"])

result = pd.DataFrame.from_dict(
    monthly_data,
    orient="index"
).sort_index()

print("\nMONTHLY SALES ANALYSIS")
print("--------------------------------")
print(result.to_string())

print("\nHighest sales month:")
print(result["gross_sales"].idxmax())

print("\nLowest sales month:")
print(result["gross_sales"].idxmin())

print("\nAnalysis completed.")