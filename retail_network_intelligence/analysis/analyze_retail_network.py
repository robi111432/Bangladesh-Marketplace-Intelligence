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
    [
        "company",
        "coverage_status",
        "source_url",
        "source_date",
        "notes"
    ]
].copy()

coverage_summary["district_coverage"] = 64

reported_locality_count_map = {
    "Pathao Courier": None,
    "Steadfast Courier": 495,
    "REDX": 493,
    "eCourier": None,
    "Paperfly": 491
}

reported_locality_unit_map = {
    "Pathao Courier": "Not reported",
    "Steadfast Courier": "Upazilas",
    "REDX": "Sub-districts",
    "eCourier": "Not reported",
    "Paperfly": "Upazilas"
}

coverage_summary["reported_locality_count"] = (
    coverage_summary["company"].map(reported_locality_count_map)
)

coverage_summary["reported_locality_unit"] = (
    coverage_summary["company"].map(reported_locality_unit_map)
)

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

# Plot reported local administrative coverage
chart_data = coverage_summary.dropna(
    subset=["reported_locality_count"]
).copy()

plt.figure(figsize=(10, 6))

plt.bar(
    chart_data["company"],
    chart_data["reported_locality_count"]
)

plt.title("Company-Reported Subdistrict / Upazila Coverage")
plt.xlabel("Courier Company")
plt.ylabel("Reported local administrative units (company terminology)")

plt.xticks(rotation=20)

for i, (_, row) in enumerate(chart_data.iterrows()):
    value = row["reported_locality_count"]
    unit = row["reported_locality_unit"]
    label = f"{int(value)} {unit}"
    plt.text(i, value + 3, label, ha="center")

plt.figtext(
    0.5,
    0.01,
    "Note: Company-stated geographic units differ; figures may not be directly comparable.",
    ha="center",
    fontsize=9
)

plt.tight_layout(rect=[0, 0.04, 1, 1])

chart_path = (
    data_folder / "courier_reported_locality_count.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.show()

print("\nChart saved to:", chart_path)
# Add evidence-quality indicators
coverage_summary["evidence_status"] = (
    "Company-reported; not independently verified"
)

coverage_summary["reported_locality_data_status"] = (
    coverage_summary["reported_locality_count"]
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
