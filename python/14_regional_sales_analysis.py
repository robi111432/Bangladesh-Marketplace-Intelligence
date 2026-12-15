import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
file_path = project_root / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"
output_path = project_root / "data" / "processed" / "regional_sales_summary.csv"

regional_data = {}

print("Starting regional sales analysis...")

for chunk in pd.read_csv(
    file_path,
    usecols=["region", "price", "quantity", "user_id"],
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
                "gross_sales": 0.0,
                "user_ids": set()
            }

        regional_data[region]["records"] += int(row["records"])
        regional_data[region]["units_sold"] += int(row["units_sold"])
        regional_data[region]["gross_sales"] += float(row["gross_sales"])

    for region, users in chunk.groupby("region")["user_id"]:
        regional_data[region]["user_ids"].update(users.dropna().unique())

rows = []

for region, values in regional_data.items():
    rows.append({
        "region": region,
        "transaction_records": values["records"],
        "units_sold": values["units_sold"],
        "total_gross_sales": values["gross_sales"],
        "unique_customers": len(values["user_ids"])
    })

result = pd.DataFrame(rows).sort_values(
    "total_gross_sales",
    ascending=False
)

result.to_csv(output_path, index=False, float_format="%.2f")

print("\nREGIONAL SALES ANALYSIS")
print("--------------------------------")
print(result.to_string(index=False))

print("\nHighest gross sales region:")
print(result.iloc[0]["region"])

print("\nLowest gross sales region:")
print(result.iloc[-1]["region"])

print(f"\nCSV saved to: {output_path}")
print("\nAnalysis completed.")
