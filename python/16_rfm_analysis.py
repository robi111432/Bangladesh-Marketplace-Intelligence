import pandas as pd

from pathlib import Path
file_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "transactions" / "extracted" / "transactions_10M.csv"

reference_date = pd.Timestamp("2024-01-01")

customer_data = {}

print("Starting RFM analysis...")

for chunk in pd.read_csv(
    file_path,
    usecols=["user_id", "timestamp", "price", "quantity"],
    chunksize=500_000
):

    chunk["timestamp"] = pd.to_datetime(chunk["timestamp"])

    chunk["gross_sales"] = chunk["price"] * chunk["quantity"]

    grouped = chunk.groupby("user_id").agg(
        last_purchase=("timestamp", "max"),
        frequency=("timestamp", "count"),
        monetary=("gross_sales", "sum")
    )

    for customer_id, row in grouped.iterrows():

        if customer_id not in customer_data:

            customer_data[customer_id] = {
                "last_purchase": row["last_purchase"],
                "frequency": int(row["frequency"]),
                "monetary": int(row["monetary"])
            }

        else:

            if row["last_purchase"] > customer_data[customer_id]["last_purchase"]:
                customer_data[customer_id]["last_purchase"] = row["last_purchase"]

            customer_data[customer_id]["frequency"] += int(row["frequency"])

            customer_data[customer_id]["monetary"] += int(row["monetary"])


rfm = pd.DataFrame.from_dict(
    customer_data,
    orient="index"
)

rfm.index.name = "customer_id"

rfm["recency"] = (
    reference_date.normalize()
    - rfm["last_purchase"].dt.normalize()
).dt.days

print("\nEarliest last-purchase date among customers:")
print(rfm["last_purchase"].min())

print("\nLatest last-purchase date among customers:")
print(rfm["last_purchase"].max())
rfm = rfm[["recency", "frequency", "monetary"]]
print("\nMaximum recency customers:")
print(rfm[rfm["recency"] == rfm["recency"].max()].head(10))

print("\nEarliest last purchase date:")
print(rfm["recency"].idxmax())

print("\nRFM ANALYSIS COMPLETED")
print("--------------------------------")

print("Total customers:", len(rfm))

print("\nFirst 10 customers:")
print(rfm.head(10).to_string())

print("\nRFM Summary:")
print(rfm.describe().to_string())

print("\nStarting RFM scoring...")

# Score Frequency and Monetary
rfm["frequency_score"] = pd.qcut(
    rfm["frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["monetary_score"] = pd.qcut(
    rfm["monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Score Recency in reverse order
rfm["recency_score"] = pd.qcut(
    rfm["recency"].rank(method="first", ascending=False),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Combine the three scores
rfm["rfm_score"] = (
    rfm["recency_score"].astype(str)
    + rfm["frequency_score"].astype(str)
    + rfm["monetary_score"].astype(str)
)

print("\nRFM scoring completed!")
print(rfm.head(10))

print("\nRECENCY SCORE DISTRIBUTION:")
print(rfm["recency_score"].value_counts().sort_index())

print("\nFREQUENCY SCORE DISTRIBUTION:")
print(rfm["frequency_score"].value_counts().sort_index())

print("\nMONETARY SCORE DISTRIBUTION:")
print(rfm["monetary_score"].value_counts().sort_index())

print("\nCOMBINED RFM SCORE COUNT:")
print(rfm["rfm_score"].nunique())

rfm["segment"] = "Other"

champions = (
    (rfm["recency_score"] >= 4) &
    (rfm["frequency_score"] >= 4) &
    (rfm["monetary_score"] >= 4)
)

rfm.loc[champions, "segment"] = "Champions"

# AT-RISK SEGMENT

at_risk = (
    (rfm["recency_score"] <= 2) &
    (rfm["frequency_score"] >= 4) &
    (rfm["monetary_score"] >= 4)
)

rfm.loc[at_risk, "segment"] = "At Risk"

# LOYAL CUSTOMERS SEGMENT

loyal_customers = (
    (rfm["recency_score"] >= 3) &
    (rfm["frequency_score"] >= 4)
)

rfm.loc[
    loyal_customers & (rfm["segment"] == "Other"),
    "segment"
] = "Loyal Customers"

potential_loyalists = (
    (rfm["recency_score"] >= 4) &
    (rfm["frequency_score"].between(2, 3))
)

rfm.loc[
    potential_loyalists & (rfm["segment"] == "Other"),
    "segment"
] = "Potential Loyalists"

new_customers = (
    (rfm["recency_score"] == 5) &
    (rfm["frequency_score"] == 1)
)

rfm.loc[
    new_customers & (rfm["segment"] == "Other"),
    "segment"
] = "New Customers"

print("\nCUSTOMER SEGMENT RESULTS:")
print(rfm["segment"].value_counts())

print("\nCUSTOMER SEGMENT PERCENTAGES:")
print(
    rfm["segment"].value_counts(normalize=True).mul(100).round(2)
)


output_folder = Path(__file__).resolve().parents[1] / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "customer_rfm_analysis.csv"

rfm.to_csv(
    output_file,
    index=True,
    index_label="user_id"
)

print("\nRFM EXPORT SUCCESSFUL")
print("File saved:", output_file)
print("Rows exported:", len(rfm))
print("Columns exported:", len(rfm.columns))

segment_summary = rfm.groupby("segment").agg(
    customer_count=("segment", "count"),
    average_recency=("recency", "mean"),
    average_frequency=("frequency", "mean"),
    average_monetary=("monetary", "mean")
).reset_index()

segment_summary["customer_percentage"] = (
    segment_summary["customer_count"]
    / len(rfm) * 100
).round(2)

segment_summary = segment_summary.sort_values(
    "customer_count",
    ascending=False
)

print("\nCUSTOMER SEGMENT SUMMARY")
print(segment_summary.to_string(index=False))

segment_summary.to_csv(
    output_folder / "customer_segment_summary.csv",
    index=False
)

print("\nSEGMENT SUMMARY EXPORTED SUCCESSFULLY")
