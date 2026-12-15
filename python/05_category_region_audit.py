import pandas as pd
from collections import Counter

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

category_counts = Counter()
region_counts = Counter()

total_rows = 0

print("Starting category and region audit...")

for chunk in pd.read_csv(
    file_path,
    usecols=["category", "region"],
    dtype="string",
    keep_default_na=False,
    chunksize=500_000
):
    total_rows += len(chunk)

    category_counts.update(chunk["category"].value_counts().to_dict())
    region_counts.update(chunk["region"].value_counts().to_dict())

def show_results(title, counts, expected):
    print(f"\n{title}")
    print("-" * 40)

    for value, count in sorted(counts.items()):
        print(f"{repr(value)}: {count:,}")

    unexpected = set(counts.keys()) - expected

    blank_count = counts.get("", 0)

    whitespace_count = sum(
        count for value, count in counts.items()
        if value != value.strip()
    )

    print("Distinct values:", len(counts))
    print("Unexpected values:", unexpected)
    print("Blank values:", blank_count)
    print("Values with surrounding whitespace:", whitespace_count)

expected_categories = {
    "Electronics", "Clothing", "Books", "Toys", "Home"
}

expected_regions = {
    "Dhaka", "Chittagong", "Sylhet", "Rajshahi"
}

print("\nTotal records:", f"{total_rows:,}")

show_results("CATEGORY AUDIT", category_counts, expected_categories)
show_results("REGION AUDIT", region_counts, expected_regions)

print("\nAudit completed.")
