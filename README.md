# Bangladesh Marketplace Intelligence

## Project Overview

Bangladesh Marketplace Intelligence is a data analytics portfolio project demonstrating how Python, machine learning, and Power BI can support analysis of customer segmentation, Bengali-language customer sentiment, and courier network coverage in Bangladesh's e-commerce sector.

The project combines three analytical modules:

1. Customer segmentation using RFM analysis on a synthetic dataset.
2. Bengali e-commerce review sentiment classification.
3. Courier network coverage research and business recommendations.

**Important:** The RFM dataset is synthetic and does not represent verified customer transactions or actual Bangladesh marketplace revenue. Sentiment categories are machine-learning predictions. Courier coverage information is company-reported and has not been independently verified.

## Project Objectives

- Demonstrate customer segmentation using Recency, Frequency, and Monetary (RFM) analysis.
- Develop a Bengali-language sentiment classification model.
- Investigate reported delivery coverage across major courier companies.
- Develop evidence-based analytical recommendations.
- Present findings through reports and Power BI visualizations.

## Technology Stack

- **Python:** Data analysis and machine learning
- **Pandas:** Data cleaning and manipulation
- **Scikit-learn:** Sentiment classification
- **TF-IDF:** Text feature extraction
- **Logistic Regression:** Sentiment classification model
- **Matplotlib:** Data visualization
- **Power BI:** Interactive dashboards
- **Visual Studio Code:** Development environment

## Project Modules

### 1. Customer Segmentation Analysis

Performed RFM analysis on a synthetic dataset containing 999,949 customer records.

Six analytical segments were identified:

| Segment | Customers | Share |
|---|---:|---:|
| Other | 456,925 | 45.69% |
| Potential Loyalists | 150,792 | 15.08% |
| Champions | 149,957 | 15.00% |
| Loyal Customers | 134,023 | 13.40% |
| At Risk | 83,519 | 8.35% |
| New Customers | 24,733 | 2.47% |

**Data limitations:**

- The dataset is synthetic.
- Transaction records are not verified orders.
- Frequency represents transaction-record counts, not verified order counts.
- Monetary values are not confirmed to be BDT or any other specific currency.
- RFM segments are analytical classifications, not predictions of future customer behavior.

The analysis demonstrates the RFM methodology and should not be interpreted as actual Bangladesh marketplace performance.

### 2. Bengali Customer Sentiment Analysis

Analyzed 15,584 original Bengali e-commerce reviews.

After removing duplicate review-label pairs and excluding conflicting review labels, 12,981 reviews were retained for model development.

The improved model combines:

- Word-level TF-IDF features
- Character-level TF-IDF features
- Logistic Regression
- Class-weight balancing

**Model evaluation:**

| Metric | Improved Model |
|---|---:|
| Test accuracy | 76.05% |
| Macro F1-score | 0.76 |

Class-level performance:

| Sentiment | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Negative | 0.704 | 0.753 | 0.728 |
| Neutral | 0.753 | 0.729 | 0.741 |
| Positive | 0.820 | 0.803 | 0.811 |

A stratified 80/20 train-test split was used with random state 42.

**Limitations:**

- The model has not undergone independent external validation.
- Predictions may be affected by informal Bengali language, spelling variations, sarcasm, and context.
- Predicted sentiment categories are not manually verified opinions.
- Review records have not been linked to individual RFM customers.

### 3. Retail Network Intelligence

Compared reported delivery coverage information for five courier companies:

- Pathao Courier
- Steadfast Courier
- REDX
- eCourier
- Paperfly

Additional reported upazila or sub-district coverage figures include:

- Steadfast: 495
- REDX: 493
- Paperfly: 491

Coverage figures are treated as company-reported information and have not been independently verified.

Reported geographic coverage does not establish actual delivery success, service quality, or availability at every address.

### 4. Business Recommendations

Combined the analytical findings to develop proposed recommendations covering:

- Customer retention and segmentation
- Customer win-back strategies
- Customer experience monitoring
- Negative feedback investigation
- Courier partner evaluation
- Business KPI development

Recommendations are proposed use cases, not proven business interventions. Real-world implementation requires validation using verified operational data.

## Power BI Dashboard

The Power BI project includes aggregate summary tables for:

- Monthly sales KPIs
- Regional sales summaries
- Category sales summaries
- Customer segment summaries

The visible Power BI model contains four aggregate summary tables and no individual customer identifiers or hidden columns were found during inspection. Power Query contains four queries connected to the intended project CSV outputs. The embedded model and all internal Power BI metadata have not been independently inspected in full, so complete publication safety cannot be guaranteed.

## Business Value

The project demonstrates analytical techniques that can support future work in:

- Customer segmentation methodology
- Bengali-language customer feedback analysis
- Customer experience monitoring
- Courier coverage research
- Business KPI design
- Data-driven decision-making

Actual business decisions require validation using verified customer, transaction, review, and delivery data.

## Project Structure
Bangladesh_Marketplace_Intelligence/
├── business_recommendations/
│   ├── analysis/
│   ├── outputs/
│   └── reports/
├── data/
│   ├── data_dictionary/
│   └── processed/
├── documentation/
├── powerbi/
├── python/
├── retail_network_intelligence/
│   ├── analysis/
│   ├── data/
│   └── reports/
├── sql/
├── BENGALI_SENTIMENT_ANALYSIS_SUMMARY.md
├── README.md
└── requirements.txt
Note: The `sql/` directory is currently empty. SQL/PostgreSQL database analysis is not claimed as an implemented module in this project.

## Project Status

The core RFM analysis, Bengali sentiment classification, courier coverage research, business recommendations, and Power BI dashboard have been developed.

Final portfolio preparation and cross-project audit remain ongoing.

## AI Assistance Disclosure

AI assistance was used during project planning, coding support, debugging, documentation, and validation. Project claims and reported results should be understood in the context of the available implementation and audit evidence.
