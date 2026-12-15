# Bengali E-Commerce Customer Sentiment Analysis

## 1. Project Overview
This module analyzes Bengali-language customer reviews from Bangladesh's e-commerce environment and classifies them into three sentiment categories:
- Positive
- Negative
- Neutral

The objective is to extract customer feedback insights that can support marketplace performance analysis and business decision-making.

## 2. Dataset
- Dataset: BECS (Bangla E-Commerce Sentiment)
- Source: Mendeley Data
- Original records: 15,584
- Original columns: `Bangla`, `Label`
- Language: Bengali
- Sentiment classes: Positive, Negative, Neutral

## 3. Data Cleaning
The following steps were performed:
1. Removed exact duplicate review-label pairs.
2. Identified 77 review texts with conflicting sentiment labels.
3. Excluded conflicting review texts from the model-ready dataset rather than arbitrarily choosing labels.

| Cleaning stage | Records |
|---|---:|
| Original dataset | 15,584 |
| After exact duplicate removal | 13,138 |
| Model-ready dataset | 12,981 |

## 4. Exploratory Analysis
The cleaned dataset contains:
- Neutral: 5,034 (38.78%)
- Positive: 4,381 (33.75%)
- Negative: 3,566 (27.47%)

## 5. Machine Learning Methodology
A stratified 80/20 train-test split was used:
- Training records: 10,384
- Testing records: 2,597
- Random state: 42

### Baseline Model
- Word-level TF-IDF
- Unigrams and bigrams
- Logistic Regression
- Class-weight balancing

### Improved Model
- Combined word-level and character-level TF-IDF
- Word n-grams: (1, 2)
- Character n-grams: (2, 5)
- Logistic Regression
- Class-weight balancing

## 6. Model Performance

| Metric | Baseline | Improved |
|---|---:|---:|
| Accuracy | 62.57% | 76.05% |
| Macro F1 | 0.63 | 0.76 |

The improved model increased accuracy by 13.48 percentage points.

### Improved Model: Class Performance

| Sentiment | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Negative | 0.704 | 0.753 | 0.728 |
| Neutral | 0.753 | 0.729 | 0.741 |
| Positive | 0.820 | 0.803 | 0.811 |

## 7. Business Applications
The analysis can help e-commerce businesses:
- Monitor customer satisfaction.
- Identify negative feedback patterns.
- Track positive and negative sentiment trends.
- Support customer-service prioritization.
- Inform marketplace and seller-quality improvements.

## 8. Limitations
- Informal Bengali language and spelling variations can affect classification.
- Sarcasm and context-dependent expressions remain challenging.
- The model has not yet undergone independent external validation.
- The test set was also used for subsequent diagnostic analysis and should not be considered an untouched external validation dataset.
- Predictions are estimates and should not be treated as verified customer opinions.

## 9. Conclusion
The combined word- and character-level TF-IDF model achieved 76.05% test accuracy and a 0.76 macro F1-score on the prepared dataset. It provides a useful baseline for Bengali e-commerce sentiment analysis and can support further marketplace intelligence development.

## 10. Key Technologies
Python, Pandas, Scikit-learn, TF-IDF, Logistic Regression, Matplotlib, VS Code.
