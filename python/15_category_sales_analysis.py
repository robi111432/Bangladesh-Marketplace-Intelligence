import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
file_path = project_root / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"
output_path = project_root / "data" / "processed" / "category_sales_summary.csv"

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
                "gross_sales": 0.0,
                "total_price": 0.0
            }

        category_data[category]["records"] += int(row["records"])
        category_data[category]["units_sold"] += int(row["units_sold"])
        category_data[category]["gross_sales"] += float(row["gross_sales"])
        category_data[category]["total_price"] += float(row["total_price"])

rows = []

for category, values in category_data.items():
    records = values["records"]

    rows.append({
        "category": category,
        "transaction_records": records,
        "units_sold": values["units_sold"],
        "total_gross_sales": values["gross_sales"],
        "avg_unit_price": (
            values["total_price"] / records if records else 0
        ),
        "avg_quantity_per_record": (
            values["units_sold"] / records if records else 0
        )
    })

result = pd.DataFrame(rows).sort_values(
    "total_gross_sales",
    ascending=False
)

result.to_csv(output_path, index=False, float_format="%.2f")

print("\nCATEGORY SALES ANALYSIS")
print("--------------------------------")
print(result.to_string(index=False))

print("\nHighest gross sales category:")
print(result.iloc[0]["category"])

print("\nLowest gross sales category:")
print(result.iloc[-1]["category"])

print(f"\nCSV saved to: {output_path}")
print("\nAnalysis completed.")
