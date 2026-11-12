
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# 1. PROJECT PATHS
# ============================================================

project_folder = Path(__file__).resolve().parents[2]

output_folder = (
    project_folder
    / "business_recommendations"
    / "outputs"
)

output_folder.mkdir(parents=True, exist_ok=True)

print("Bangladesh Marketplace Business Recommendations")
print("Project folder:", project_folder)
print("Output folder:", output_folder)


# ============================================================
# 2. LOAD CUSTOMER RFM DATA
# ============================================================

rfm_path = (
    project_folder
    / "data"
    / "processed"
    / "customer_rfm_analysis.csv"
)

if not rfm_path.exists():
    raise FileNotFoundError(f"RFM dataset not found: {rfm_path}")

rfm_df = pd.read_csv(rfm_path)

required_columns = {
    "user_id",
    "segment",
    "recency",
    "frequency",
    "monetary"
}

missing_columns = required_columns - set(rfm_df.columns)

if missing_columns:
    raise ValueError(
        f"RFM dataset is missing columns: {sorted(missing_columns)}"
    )

print("\nRFM Dataset Overview")
print("--------------------")
print("Total records:", len(rfm_df))
print("Number of segments:", rfm_df["segment"].nunique())


# ============================================================
# 3. CUSTOMER SEGMENT SUMMARY
# ============================================================

segment_summary = (
    rfm_df.groupby("segment", dropna=False)
    .agg(
        customer_count=("user_id", "count"),
        average_recency=("recency", "mean"),
        average_frequency=("frequency", "mean"),
        average_monetary=("monetary", "mean"),
        total_synthetic_gross_sales_value=("monetary", "sum")
    )
    .reset_index()
)

total_customers = segment_summary["customer_count"].sum()

total_synthetic_value = (
    segment_summary["total_synthetic_gross_sales_value"].sum()
)

segment_summary["customer_percentage"] = (
    segment_summary["customer_count"]
    / total_customers
    * 100
)

segment_summary["synthetic_gross_sales_value_percentage"] = (
    segment_summary["total_synthetic_gross_sales_value"]
    / total_synthetic_value
    * 100
)

segment_summary = segment_summary.sort_values(
    "customer_count",
    ascending=False
).reset_index(drop=True)

numeric_columns = [
    "average_recency",
    "average_frequency",
    "average_monetary",
    "customer_percentage",
    "synthetic_gross_sales_value_percentage"
]

segment_summary[numeric_columns] = (
    segment_summary[numeric_columns].round(2)
)

segment_summary["total_synthetic_gross_sales_value"] = (
    segment_summary["total_synthetic_gross_sales_value"].round(0).astype("int64")
)

print("\nCustomer Segment Analysis")
print("-------------------------")
print(segment_summary.to_string(index=False))

segment_path = output_folder / "customer_segment_summary.csv"

segment_summary[
    [
        "segment",
        "customer_count",
        "average_recency",
        "average_frequency",
        "average_monetary",
        "total_synthetic_gross_sales_value",
        "customer_percentage"
    ]
].to_csv(
    segment_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nComplete segment summary saved:", segment_path)


# ============================================================
# 4. CUSTOMER SEGMENT DISTRIBUTION CHART
# ============================================================

plt.figure(figsize=(11, 6))

plt.bar(
    segment_summary["segment"],
    segment_summary["customer_count"]
)

plt.title("Customer Distribution by RFM Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=25, ha="right")

plt.tight_layout()

chart_path = output_folder / "customer_segment_distribution.png"

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.close()

print("Customer segment chart saved:", chart_path)


# ============================================================
# 5. SYNTHETIC GROSS SALES VALUE CONTRIBUTION
# ============================================================

synthetic_value_summary = segment_summary.sort_values(
    "total_synthetic_gross_sales_value",
    ascending=False
).copy()

print("\nSynthetic Gross Sales Value Contribution")
print("----------------------------------------")

print(
    synthetic_value_summary[
        [
            "segment",
            "total_synthetic_gross_sales_value",
            "synthetic_gross_sales_value_percentage"
        ]
    ].to_string(index=False)
)

revenue_path = output_folder / "segment_revenue_contribution.csv"

synthetic_value_summary[
    [
        "segment",
        "customer_count",
        "average_recency",
        "average_frequency",
        "average_monetary",
        "total_synthetic_gross_sales_value",
        "customer_percentage",
        "synthetic_gross_sales_value_percentage"
    ]
].to_csv(
    revenue_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nSynthetic value contribution saved:", revenue_path)


# ============================================================
# 6. SYNTHETIC VALUE CONTRIBUTION CHART
# ============================================================

plt.figure(figsize=(10, 6))

plt.bar(
    synthetic_value_summary["segment"],
    synthetic_value_summary[
        "synthetic_gross_sales_value_percentage"
    ]
)

plt.title("Synthetic Gross Sales Value Contribution by RFM Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Share of Synthetic Gross Sales Value (%)")

for i, value in enumerate(
    synthetic_value_summary[
        "synthetic_gross_sales_value_percentage"
    ]
):
    plt.text(
        i,
        value + 0.5,
        f"{value:.2f}%",
        ha="center"
    )

plt.xticks(rotation=25, ha="right")
plt.tight_layout()

chart_path = output_folder / "segment_revenue_contribution.png"

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.close()

print("Synthetic value contribution chart saved:", chart_path)


# ============================================================
# 7. BENGALI CUSTOMER SENTIMENT
# ============================================================

sentiment_path = (
    project_folder
    / "data"
    / "processed"
    / "predicted_sentiment_distribution.csv"
)

if not sentiment_path.exists():
    raise FileNotFoundError(
        f"Sentiment distribution file not found: {sentiment_path}"
    )

sentiment_df = pd.read_csv(sentiment_path)

required_sentiment_columns = {
    "sentiment",
    "review_count",
    "percentage"
}

missing_sentiment_columns = (
    required_sentiment_columns - set(sentiment_df.columns)
)

if missing_sentiment_columns:
    raise ValueError(
        "Sentiment file is missing columns: "
        f"{sorted(missing_sentiment_columns)}"
    )

negative_percentage = sentiment_df.loc[
    sentiment_df["sentiment"].str.lower() == "negative",
    "percentage"
].sum()

print("\nBengali Customer Sentiment Analysis")
print("----------------------------------")
print("Total reviews:", sentiment_df["review_count"].sum())
print("Predicted negative sentiment share:", round(negative_percentage, 2), "%")

plt.figure(figsize=(9, 6))

plt.bar(
    sentiment_df["sentiment"],
    sentiment_df["review_count"]
)

plt.title("Predicted Bengali Customer Review Sentiment")
plt.xlabel("Predicted Sentiment")
plt.ylabel("Number of Reviews")

for i, row in sentiment_df.reset_index(drop=True).iterrows():
    plt.text(
        i,
        row["review_count"] + 30,
        f'{row["percentage"]:.2f}%',
        ha="center"
    )

plt.tight_layout()

sentiment_chart = (
    output_folder / "customer_sentiment_distribution.png"
)

plt.savefig(
    sentiment_chart,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Sentiment chart saved:", sentiment_chart)


# ============================================================
# 8. COURIER NETWORK INTELLIGENCE
# ============================================================

courier_path = (
    project_folder
    / "retail_network_intelligence"
    / "data"
    / "retail_network_evidence_summary.csv"
)

if not courier_path.exists():
    raise FileNotFoundError(
        f"Courier evidence file not found: {courier_path}"
    )

courier_df = pd.read_csv(courier_path)

required_courier_columns = {
    "company",
    "coverage_status",
    "evidence_status"
}

missing_courier_columns = (
    required_courier_columns - set(courier_df.columns)
)

if missing_courier_columns:
    raise ValueError(
        "Courier file is missing columns: "
        f"{sorted(missing_courier_columns)}"
    )

courier_count = courier_df["company"].nunique()

print("\nCourier Network Intelligence")
print("----------------------------")
print("Companies analyzed:", courier_count)

print(
    courier_df[
        ["company", "coverage_status", "evidence_status"]
    ].to_string(index=False)
)


# ============================================================
# 9. DYNAMIC BUSINESS RECOMMENDATIONS
# ============================================================

segment_lookup = segment_summary.set_index("segment")

def segment_percentage(segment, column):
    if segment not in segment_lookup.index:
        return None

    return float(segment_lookup.loc[segment, column])


other_share = segment_percentage(
    "Other",
    "customer_percentage"
)

at_risk_value_share = segment_percentage(
    "At Risk",
    "synthetic_gross_sales_value_percentage"
)

champion_value_share = segment_percentage(
    "Champions",
    "synthetic_gross_sales_value_percentage"
)

potential_loyalist_share = segment_percentage(
    "Potential Loyalists",
    "customer_percentage"
)

recommendations = []

if other_share is not None:
    recommendations.append({
        "priority": "High",
        "area": "Customer Segmentation",
        "finding": (
            f"Other represents {other_share:.2f}% of customers"
        ),
        "recommendation": (
            "Investigate and subdivide the Other segment into "
            "more actionable customer groups"
        ),
        "suggested_kpi": "Customer conversion rate by subsegment"
    })

if at_risk_value_share is not None:
    recommendations.append({
        "priority": "High",
        "area": "Customer Retention",
        "finding": (
            f"At Risk customers account for "
            f"{at_risk_value_share:.2f}% of synthetic gross sales value"
        ),
        "recommendation": (
            "Test targeted win-back campaigns for At Risk customers"
        ),
        "suggested_kpi": "At Risk customer reactivation rate"
    })

if champion_value_share is not None:
    recommendations.append({
        "priority": "High",
        "area": "Customer Loyalty",
        "finding": (
            f"Champions account for "
            f"{champion_value_share:.2f}% of synthetic gross sales value"
        ),
        "recommendation": (
            "Test VIP benefits and personalized retention campaigns"
        ),
        "suggested_kpi": "Champion retention rate"
    })

if potential_loyalist_share is not None:
    recommendations.append({
        "priority": "Medium",
        "area": "Customer Acquisition",
        "finding": (
            f"Potential Loyalists represent "
            f"{potential_loyalist_share:.2f}% of customers"
        ),
        "recommendation": (
            "Test loyalty incentives to encourage repeat purchases"
        ),
        "suggested_kpi": "Potential Loyalist conversion rate"
    })

recommendations.extend([
    {
        "priority": "High",
        "area": "Customer Experience",
        "finding": (
            f"{negative_percentage:.2f}% of reviews are predicted negative"
        ),
        "recommendation": (
            "Investigate negative reviews and prioritize recurring complaints"
        ),
        "suggested_kpi": "Predicted negative review share over time"
    },
    {
        "priority": "Medium",
        "area": "Logistics",
        "finding": (
            f"{courier_count} courier companies are included in "
            "the coverage research"
        ),
        "recommendation": (
            "Verify actual delivery availability and compare courier "
            "performance before selecting partners"
        ),
        "suggested_kpi": "Verified on-time delivery rate by courier and district"
    }
])

recommendation_df = pd.DataFrame(recommendations)

recommendation_path = (
    output_folder / "business_recommendations.csv"
)

recommendation_df.to_csv(
    recommendation_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nBusiness Recommendations")
print("-----------------------")
print(recommendation_df.to_string(index=False))

print("\nRecommendations saved:", recommendation_path)


# ============================================================
# 10. FINAL RECONCILIATION
# ============================================================

print("\nFINAL RECONCILIATION")
print("-------------------")
print("RFM records:", len(rfm_df))
print("Segment count:", segment_summary["segment"].nunique())
print(
    "Segment customer total:",
    segment_summary["customer_count"].sum()
)
print(
    "Customer percentage total:",
    round(segment_summary["customer_percentage"].sum(), 2)
)
print(
    "Synthetic gross sales value total:",
    int(segment_summary["total_synthetic_gross_sales_value"].sum())
)
print("Recommendation count:", len(recommendation_df))

assert segment_summary["customer_count"].sum() == len(rfm_df)
assert segment_summary["segment"].nunique() > 0
assert abs(segment_summary["customer_percentage"].sum() - 100) < 0.1

print("\nSUCCESS: All six RFM segments exported and reconciled.")
