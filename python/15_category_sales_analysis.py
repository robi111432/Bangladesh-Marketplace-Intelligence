import pandas as pd

file_path = r"C:\Users\ROBI\Downloads\Job\Project 1-Bangladesh_Marketplace_Intelligence\data\raw\transactions\extracted\transactions_10M.csv"

category_data = {}

print("Starting category sales analysis...")

for chunk in pd.read_csv(
    file_path,
    usecols=["category", "price", "quantity"],
    chunksize=500_000
):
    chunk["gross_sales"] = chunk["price"] * chunk["quantity"]

    grouped = chunk.groupby("category").agg(
        records=("gross_sales", "count"),
        units_sold=("quantity", "sum"),
        gross_sales=("gross_sales", "sum"),
        total_price=("price", "sum")
    )

    for category, row in grouped.iterrows():
        if category not in category_data:
            category_data[category] = {
                "records": 0,
                "units_sold": 0,
                "gross_sales": 0,
                "total_price": 0
            }

        category_data[category]["records"] += int(row["records"])
        category_data[category]["units_sold"] += int(row["units_sold"])
        category_data[category]["gross_sales"] += int(row["gross_sales"])
        category_data[category]["total_price"] += int(row["total_price"])

result = pd.DataFrame.from_dict(
    category_data,
    orient="index"
)

result["average_price_per_record"] = (
    result["total_price"] / result["records"]
)

result = result.sort_values(
    "gross_sales",
    ascending=False
)

print("\nCATEGORY SALES ANALYSIS")
print("--------------------------------")
print(result.to_string())

print("\nHighest gross sales category:")
print(result["gross_sales"].idxmax())

print("\nLowest gross sales category:")
print(result["gross_sales"].idxmin())

print("\nAnalysis completed.")