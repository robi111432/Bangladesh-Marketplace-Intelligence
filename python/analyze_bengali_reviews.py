
import pandas as pd
from pathlib import Path

# Dataset location
project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder
    / "data"
    / "raw"
    / "reviews"
    / "BECS A dataset for multi-class sentiment analysis"
    / "BECS Dataset.csv"
)
# Load dataset
df = pd.read_csv(file_path)

# Display basic information
print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- SENTIMENT DISTRIBUTION ---")
print(df["Label"].value_counts())

print("\n--- SENTIMENT PERCENTAGES ---")
print(
    (df["Label"].value_counts(normalize=True) * 100)
    .round(2)
)

print("\n--- UNIQUE SENTIMENT LABELS ---")
print(df["Label"].unique())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- DUPLICATE REVIEW EXAMPLES ---")

duplicates = df[df.duplicated(subset=["Bangla"], keep=False)]

print(duplicates.head(15).to_string(index=False))

print("\n--- REVIEWS WITH CONFLICTING LABELS ---")

label_counts = df.groupby("Bangla")["Label"].nunique()

conflicting_reviews = label_counts[label_counts > 1]

print("Reviews with multiple sentiment labels:",
      len(conflicting_reviews))

print("\n--- EXACT DUPLICATE ROW COUNT ---")
print(df.duplicated().sum())

print("\n--- CONFLICTING REVIEW EXAMPLES ---")

conflict_texts = conflicting_reviews.index

conflict_examples = (
    df[df["Bangla"].isin(conflict_texts)]
    .sort_values("Bangla")
)

print(conflict_examples.head(30).to_string(index=False))

print("\n--- ALL CONFLICTING REVIEWS ---")

conflict_summary = (
    df[df["Bangla"].isin(conflict_texts)]
    .groupby(["Bangla", "Label"])
    .size()
    .unstack(fill_value=0)
)

print(conflict_summary.to_string())

print("\nTotal conflicting review texts:",
      len(conflict_summary))

# Remove exact duplicate review-label pairs
df_dedup = df.drop_duplicates(
    subset=["Bangla", "Label"]
).copy()

# Exclude reviews with conflicting sentiment labels
df_model = df_dedup[
    ~df_dedup["Bangla"].isin(conflict_texts)
].copy()

# Create processed data folder
output_folder = project_folder / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

# Save both datasets
df_dedup.to_csv(
    output_folder / "bengali_reviews_deduplicated.csv",
    index=False,
    encoding="utf-8-sig"
)

df_model.to_csv(
    output_folder / "bengali_reviews_model_ready.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- CLEANING RESULTS ---")
print("Original rows:", len(df))
print("After exact deduplication:", len(df_dedup))
print("Model-ready rows:", len(df_model))
print("Conflicting review texts excluded:", len(conflict_texts))
print("Saved datasets to:", output_folder)

print("\n--- CLEANED SENTIMENT DISTRIBUTION ---")

sentiment_counts = df_model["Label"].value_counts()

print(sentiment_counts)

print("\n--- CLEANED SENTIMENT PERCENTAGES ---")

sentiment_percentages = (
    df_model["Label"].value_counts(normalize=True) * 100
).round(2)

print(sentiment_percentages)

print("\n--- FINAL DATASET SIZE ---")
print(len(df_model))

sentiment_summary = (
    df_model["Label"]
    .value_counts()
    .rename_axis("sentiment")
    .reset_index(name="review_count")
)

sentiment_summary["percentage"] = (
    sentiment_summary["review_count"]
    / sentiment_summary["review_count"].sum()
    * 100
).round(2)

sentiment_summary.to_csv(
    output_folder / "sentiment_distribution.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- EXPORTED SENTIMENT SUMMARY ---")
print(sentiment_summary)

from sklearn.model_selection import train_test_split

# Features and target
X = df_model["Bangla"]
y = df_model["Label"]

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining and testing split:")
print("Training reviews:", len(X_train))
print("Testing reviews:", len(X_test))

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Build the machine learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        max_features=10000,
        ngram_range=(1, 2)
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])

# Train the model
model.fit(X_train, y_train)

print("\nBengali sentiment model trained successfully!")

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Predict sentiment for test reviews
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\n--- MODEL PERFORMANCE ---")
print(f"Accuracy: {accuracy:.2%}")

# Detailed classification report
print("\n--- CLASSIFICATION REPORT ---")
print(classification_report(y_test, y_pred))

# Confusion matrix
print("\n--- CONFUSION MATRIX ---")
print(confusion_matrix(y_test, y_pred))

# Create a table of actual and predicted sentiments
results = pd.DataFrame({
    "review": X_test.reset_index(drop=True),
    "actual_sentiment": y_test.reset_index(drop=True),
    "predicted_sentiment": y_pred
})

# Select incorrectly classified reviews
errors = results[
    results["actual_sentiment"] != results["predicted_sentiment"]
]

print("\n--- MISCLASSIFIED REVIEWS ---")
print("Total incorrect predictions:", len(errors))

print(
    errors.head(15).to_string(index=False)
)

from sklearn.pipeline import FeatureUnion
from sklearn.metrics import f1_score

# Combine word and character features
combined_features = FeatureUnion([
    ("word_tfidf", TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),
        max_features=10000
    )),
    ("char_tfidf", TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 5),
        max_features=20000
    ))
])

# Build improved model
improved_model = Pipeline([
    ("features", combined_features),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])

# Train improved model
improved_model.fit(X_train, y_train)

# Evaluate improved model
improved_pred = improved_model.predict(X_test)

print("\n--- IMPROVED MODEL PERFORMANCE ---")
print(
    f"Accuracy: {accuracy_score(y_test, improved_pred):.2%}"
)
print(
    f"Macro F1-score: {f1_score(y_test, improved_pred, average='macro'):.2f}"
)

print("\n--- IMPROVED CLASSIFICATION REPORT ---")
print(
    classification_report(
        y_test,
        improved_pred,
        digits=3
    )
)

print("\n--- IMPROVED CONFUSION MATRIX ---")
print(
    confusion_matrix(
        y_test,
        improved_pred
    )
)

import joblib

# Save the improved model
model_path = output_folder / "bengali_sentiment_model.pkl"

joblib.dump(improved_model, model_path)

print("\n--- MODEL SAVED ---")
print("Saved to:", model_path)

from sklearn.metrics import precision_recall_fscore_support

# Calculate class-level performance
precision, recall, f1, support = precision_recall_fscore_support(
    y_test,
    improved_pred,
    labels=["Negative", "Neutral", "Positive"]
)

evaluation_df = pd.DataFrame({
    "sentiment": ["Negative", "Neutral", "Positive"],
    "precision": precision.round(3),
    "recall": recall.round(3),
    "f1_score": f1.round(3),
    "support": support
})

# Export evaluation results
evaluation_df.to_csv(
    output_folder / "sentiment_model_evaluation.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- EVALUATION RESULTS EXPORTED ---")
print(evaluation_df)

# Predict sentiment for all model-ready reviews
all_predictions = improved_model.predict(df_model["Bangla"])

# Create prediction dataset
prediction_df = df_model.copy()
prediction_df["Predicted_Label"] = all_predictions

# Export predictions
prediction_df.to_csv(
    output_folder / "bengali_review_predictions.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- ALL REVIEW PREDICTIONS EXPORTED ---")
print("Total predictions:", len(prediction_df))
print(prediction_df.head())

# Compare actual and predicted labels
prediction_agreement = (
    prediction_df["Label"] == prediction_df["Predicted_Label"]
).mean() * 100

print("\n--- PREDICTION AGREEMENT ---")
print(f"Agreement: {prediction_agreement:.2f}%")

print("\n--- PREDICTED SENTIMENT DISTRIBUTION ---")
print(prediction_df["Predicted_Label"].value_counts())

predicted_summary = (
    prediction_df["Predicted_Label"]
    .value_counts()
    .rename_axis("sentiment")
    .reset_index(name="review_count")
)

predicted_summary["percentage"] = (
    predicted_summary["review_count"]
    / predicted_summary["review_count"].sum()
    * 100
).round(2)

predicted_summary.to_csv(
    output_folder / "predicted_sentiment_distribution.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--- PREDICTED DISTRIBUTION EXPORTED ---")
print(predicted_summary)

import matplotlib.pyplot as plt

# Create sentiment distribution chart
plt.figure(figsize=(9, 6))

plt.bar(
    predicted_summary["sentiment"],
    predicted_summary["review_count"]
)

plt.title("Bangladesh E-Commerce Review Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

for i, row in predicted_summary.iterrows():
    plt.text(
        i,
        row["review_count"] + 50,
        f'{row["percentage"]:.2f}%',
        ha="center"
    )

plt.tight_layout()

# Save chart
chart_path = output_folder / "predicted_sentiment_distribution.png"

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.show()

print("\nChart saved to:", chart_path)

# Compare baseline and improved models
model_comparison = pd.DataFrame({
    "Model": ["Baseline TF-IDF", "Improved Word + Char TF-IDF"],
    "Accuracy": [0.6257, 0.7605],
    "Macro F1": [0.63, 0.76]
})

ax = model_comparison.set_index("Model").plot(
    kind="bar",
    figsize=(10, 6)
)

ax.set_title("Baseline vs Improved Sentiment Model")
ax.set_ylabel("Score")
ax.set_xlabel("Model")
ax.set_ylim(0, 1)
ax.legend(title="Metric")
plt.xticks(rotation=0)
plt.tight_layout()

comparison_path = (
    output_folder / "sentiment_model_comparison.png"
)

plt.savefig(comparison_path, dpi=300, bbox_inches="tight")
plt.show()

print("\nModel comparison chart saved to:", comparison_path)

from sklearn.metrics import confusion_matrix

# Generate confusion matrix
cm = confusion_matrix(
    y_test,
    improved_pred,
    labels=["Negative", "Neutral", "Positive"]
)

confusion_df = pd.DataFrame(
    cm,
    index=["Actual Negative", "Actual Neutral", "Actual Positive"],
    columns=["Predicted Negative", "Predicted Neutral", "Predicted Positive"]
)

confusion_path = output_folder / "sentiment_confusion_matrix.csv"

confusion_df.to_csv(
    confusion_path,
    encoding="utf-8-sig"
)

print("\nConfusion matrix:")
print(confusion_df)

print("\nConfusion matrix saved to:", confusion_path)