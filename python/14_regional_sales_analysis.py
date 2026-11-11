import pandas as pd

file_path = r"C:\Users\ROBI\Downloads\Job\Project 1-Bangladesh_Marketplace_Intelligence\data\raw\transactions\extracted\transactions_10M.csv"

regional_data = {}

print("Starting regional sales analysis...")

for chunk in pd.read_csv(
    file_path,
    usecols=["region", "price", "quantity"],
    chunksize=500_000
):
    chunk["gross_sales"] = chunk["price"] * chunk["quantity"]

    grouped = chunk.groupby("region").agg(
        records=("gross_sales", "count"),
        units_sold=("quantity", "sum"),
        gross_sales=("gross_sales", "sum")
    )

    for region, row in grouped.iterrows():
        if region not in regional_data:
            regional_data[region] = {
                "records": 0,
                "units_sold": 0,
                "gross_sales": 0
            }

        regional_data[region]["records"] += int(row["records"])
        regional_data[region]["units_sold"] += int(row["units_sold"])
        regional_data[region]["gross_sales"] += int(row["gross_sales"])

result = pd.DataFrame.from_dict(
    regional_data,
    orient="index"
).sort_values("gross_sales", ascending=False)

print("\nREGIONAL SALES ANALYSIS")
print("--------------------------------")
print(result.to_string())

print("\nHighest gross sales region:")
print(result["gross_sales"].idxmax())

print("\nLowest gross sales region:")
print(result["gross_sales"].idxmin())

print("\nAnalysis completed.")