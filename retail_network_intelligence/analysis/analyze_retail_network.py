from pathlib import Path
import pandas as pd

# Locate project folders
module_folder = Path(__file__).resolve().parent.parent
data_folder = module_folder / "data"

file_path = data_folder / "retail_network_template.csv"

# Load dataset
df = pd.read_csv(file_path)

# Validate records
print("\nRetail Network Dataset")
print("----------------------")

print("Total companies:", df["company"].nunique())
print("Total records:", len(df))
print("\nCompany list:")
print(df["company"].to_list())

print("\nMissing values:")
print(df.isnull().sum())

print("\nCoverage records:")
print(df[["company", "coverage_status"]].to_string(index=False))

# Create company coverage comparison
coverage_summary = df[
    ["company", "coverage_status"]
].copy()

coverage_summary["district_coverage"] = 64

coverage_summary["upazila_coverage"] = [
    None,
    495,
    493,
    None,
    491
]

# Export comparison
output_path = (
    data_folder / "retail_network_coverage_summary.csv"
)

coverage_summary.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nCoverage Comparison:")
print(coverage_summary.to_string(index=False))

print("\nSaved to:", output_path)

import matplotlib.pyplot as plt

# Plot reported upazila coverage
chart_data = coverage_summary.dropna(
    subset=["upazila_coverage"]
).copy()

plt.figure(figsize=(10, 6))

plt.bar(
    chart_data["company"],
    chart_data["upazila_coverage"]
)

plt.title("Reported Upazila Coverage by Courier Company")
plt.xlabel("Courier Company")
plt.ylabel("Reported Upazilas")

plt.xticks(rotation=20)

for i, value in enumerate(chart_data["upazila_coverage"]):
    plt.text(i, value + 3, str(int(value)), ha="center")

plt.tight_layout()

chart_path = (
    data_folder / "courier_upazila_coverage.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.show()

print("\nChart saved to:", chart_path)
# Add evidence-quality indicators
coverage_summary["evidence_status"] = (
    "Company-reported; not independently verified"
)

coverage_summary["upazila_data_status"] = (
    coverage_summary["upazila_coverage"]
    .apply(
        lambda value:
        "Reported figure available"
        if pd.notna(value)
        else "Not available in initial research"
    )
)

# Save evidence-aware comparison
evidence_path = (
    data_folder / "retail_network_evidence_summary.csv"
)

coverage_summary.to_csv(
    evidence_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nEvidence-aware coverage summary:")
print(coverage_summary.to_string(index=False))

print("\nSaved to:", evidence_path)