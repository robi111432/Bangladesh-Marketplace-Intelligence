import pandas as pd
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
file_path = project_root / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"
output_path = project_root / "data" / "processed" / "monthly_sales_kpis.csv"

monthly_data = {}

print("Starting monthly sales analysis...")

for chunk in pd.read_csv(
    file_path,
    usecols=["timestamp", "price", "quantity", "user_id"],
    chunksize=500_000
):
    chunk["timestamp"] = pd.to_datetime(chunk["timestamp"])
    chunk["month"] = chunk["timestamp"].dt.to_period("M")
    chunk["gross_sales_value"] = chunk["price"] * chunk["quantity"]

    grouped = chunk.groupby("month").agg(
        records=("gross_sales_value", "count"),
        gross_sales=("gross_sales_value", "sum")
    )

    for month, row in grouped.iterrows():
        if month not in monthly_data:
            monthly_data[month] = {
                "records": 0,
                "gross_sales": 0.0,
                "user_ids": set()
            }

        monthly_data[month]["records"] += int(row["records"])
        monthly_data[month]["gross_sales"] += float(row["gross_sales"])

    for month, users in chunk.groupby("month")["user_id"]:
        monthly_data[month]["user_ids"].update(users.dropna().unique())

rows = []

for month, values in monthly_data.items():
    rows.append({
        "sales_month": str(month),
        "monthly_gross_sales": values["gross_sales"],
        "monthly_active_customers": len(values["user_ids"]),
        "avg_gross_sales_per_record": (
            values["gross_sales"] / values["records"]
            if values["records"] else 0
        )
    })

result = pd.DataFrame(rows).sort_values("sales_month")

result.to_csv(output_path, index=False, float_format="%.2f")

print("\nMONTHLY SALES ANALYSIS")
print("--------------------------------")
print(result.to_string(index=False))

print("\nHighest sales month:")
print(result.loc[result["monthly_gross_sales"].idxmax(), "sales_month"])

print("\nLowest sales month:")
print(result.loc[result["monthly_gross_sales"].idxmin(), "sales_month"])

print(f"\nCSV saved to: {output_path}")
print("\nAnalysis completed.")
