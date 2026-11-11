from pathlib import Path
import pandas as pd

# Locate project folders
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

# Load customer RFM analysis
rfm_path = (
    project_folder
    / "data"
    / "processed"
    / "customer_rfm_analysis.csv"
)

rfm_df = pd.read_csv(rfm_path)

print("\nRFM Dataset Overview")
print("--------------------")
print("Total records:", len(rfm_df))
print("\nColumns:")
print(rfm_df.columns.tolist())

print("\nFirst five records:")
print(rfm_df.head().to_string(index=False))

print("\nMissing values:")
print(rfm_df.isnull().sum())

# Analyze customer segments
segment_summary = (
    rfm_df.groupby("segment")
    .agg(
        customer_count=("user_id", "count"),
        average_recency=("recency", "mean"),
        average_frequency=("frequency", "mean"),
        average_monetary=("monetary", "mean"),
        total_monetary=("monetary", "sum")
    )
    .reset_index()
)

# Calculate customer percentage
segment_summary["customer_percentage"] = (
    segment_summary["customer_count"]
    / segment_summary["customer_count"].sum()
    * 100
).round(2)

segment_summary = segment_summary.round(2)

# Sort by customer count
segment_summary = segment_summary.sort_values(
    "customer_count",
    ascending=False
)

print("\nCustomer Segment Analysis")
print("-------------------------")
print(segment_summary.to_string(index=False))

# Export results
segment_path = output_folder / "customer_segment_summary.csv"

segment_summary.to_csv(
    segment_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nSegment summary saved to:", segment_path)

import matplotlib.pyplot as plt

# Customer segment distribution chart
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

chart_path = (
    output_folder / "customer_segment_distribution.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.show()

print("\nCustomer segment chart saved to:", chart_path)

# Rank segments by total monetary value
revenue_summary = segment_summary.sort_values(
    "total_monetary",
    ascending=False
).copy()

total_revenue = revenue_summary["total_monetary"].sum()

revenue_summary["revenue_percentage"] = (
    revenue_summary["total_monetary"]
    / total_revenue
    * 100
).round(2)

print("\nRevenue Contribution by Customer Segment")
print("----------------------------------------")

print(
    revenue_summary[
        [
            "segment",
            "total_monetary",
            "revenue_percentage"
        ]
    ].to_string(index=False)
)

# Export revenue analysis
revenue_path = (
    output_folder / "segment_revenue_contribution.csv"
)

revenue_summary.to_csv(
    revenue_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nRevenue analysis saved to:", revenue_path)

# Revenue contribution chart
plt.figure(figsize=(10, 6))

plt.bar(
    revenue_summary["segment"],
    revenue_summary["revenue_percentage"]
)

plt.title("Revenue Contribution by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Revenue Contribution (%)")

plt.xticks(rotation=25, ha="right")

for i, value in enumerate(
    revenue_summary["revenue_percentage"]
):
    plt.text(i, value + 0.5, f"{value:.2f}%", ha="center")

plt.tight_layout()

chart_path = (
    output_folder / "segment_revenue_contribution.png"
)

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.show()

print("\nRevenue chart saved to:", chart_path)

# Load Bengali sentiment analysis results
sentiment_path = (
    project_folder
    / "data"
    / "processed"
    / "predicted_sentiment_distribution.csv"
)

sentiment_df = pd.read_csv(sentiment_path)

print("\nBengali Customer Sentiment Analysis")
print("----------------------------------")
print("Total reviews:", sentiment_df["review_count"].sum())

print(
    sentiment_df.to_string(index=False)
)

# Predicted customer sentiment chart
plt.figure(figsize=(9, 6))

plt.bar(
    sentiment_df["sentiment"],
    sentiment_df["review_count"]
)

plt.title("Predicted Bengali Customer Review Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

for i, row in sentiment_df.iterrows():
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

plt.show()

print("\nSentiment chart saved to:", sentiment_chart)

# Load courier network intelligence
courier_path = (
    project_folder
    / "retail_network_intelligence"
    / "data"
    / "retail_network_evidence_summary.csv"
)

courier_df = pd.read_csv(courier_path)

print("\nCourier Network Intelligence")
print("----------------------------")
print("Companies analyzed:", courier_df["company"].nunique())

print(
    courier_df[
        ["company", "coverage_status", "evidence_status"]
    ].to_string(index=False)
)

# Generate evidence-based business recommendations

recommendations = [
    {
        "priority": "High",
        "area": "Customer Segmentation",
        "finding": "Other represents 45.69% of customers",
        "recommendation": "Investigate and subdivide the Other segment into more actionable customer groups",
        "suggested_kpi": "Customer conversion rate by subsegment"
    },
    {
        "priority": "High",
        "area": "Customer Retention",
        "finding": "At Risk customers contribute 11.85% of revenue",
        "recommendation": "Launch targeted win-back campaigns for At Risk customers",
        "suggested_kpi": "At Risk customer reactivation rate"
    },
    {
        "priority": "High",
        "area": "Customer Loyalty",
        "finding": "Champions contribute 21.88% of revenue",
        "recommendation": "Introduce VIP benefits and personalized retention campaigns",
        "suggested_kpi": "Champion retention rate"
    },
    {
        "priority": "Medium",
        "area": "Customer Acquisition",
        "finding": "Potential Loyalists represent 15.08% of customers",
        "recommendation": "Use loyalty incentives to encourage repeat purchases",
        "suggested_kpi": "Potential Loyalist conversion rate"
    },
    {
        "priority": "High",
        "area": "Customer Experience",
        "finding": "29.37% of reviews are predicted negative",
        "recommendation": "Investigate negative reviews and prioritize recurring complaints",
        "suggested_kpi": "Negative review share over time"
    },
    {
        "priority": "Medium",
        "area": "Logistics",
        "finding": "Five courier companies report nationwide district coverage",
        "recommendation": "Verify actual delivery availability and compare courier performance before selecting partners",
        "suggested_kpi": "On-time delivery rate by courier and district"
    }
]

recommendation_df = pd.DataFrame(recommendations)

# Export recommendations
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

print("\nRecommendations saved to:", recommendation_path)