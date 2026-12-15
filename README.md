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

Performed RFM analysis on a synthetic dataset containing 999,949 distinct customer IDs.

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
- "New Customers" is an RFM-based proxy using recent activity and a single recorded transaction; customer tenure and acquisition dates are not verified.
- Quintile scoring uses rank(method="first"), so customers with identical raw values may receive different scores.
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
- The held-out test split was also used for diagnostic analysis, so the reported metrics should be interpreted as internal evaluation rather than independent validation.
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

Additional company-reported locality figures (using different geographic units) include:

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

## Data Sources and Attribution

Dataset origins, DOIs, licences, attribution details, and instructions for obtaining the raw datasets are documented in [documentation/data_sources.md](documentation/data_sources.md).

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
│   └── data_sources.md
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

The project includes completed RFM analysis, Bengali sentiment classification, courier coverage research, business recommendations, and a Power BI dashboard. Analytical limitations and data-source qualifications are documented throughout the project.

## AI Assistance Disclosure

AI assistance was used during project planning, coding support, debugging, documentation, and validation. Project claims and reported results should be understood in the context of the available implementation and audit evidence.











## Setup and Reproducibility

### Python Environment

Install dependencies with `python -m pip install -r requirements.txt`.

Source datasets are not included. See [Data Sources](documentation/data_sources.md) for attribution and expected file locations.

Python scripts are in the `python/` directory. Not every script generates a saved output file.

### Power BI Dashboard Refresh

The Power BI report requires four processed CSV files in `data/processed/`: `monthly_sales_kpis.csv`, `regional_sales_summary.csv`, `category_sales_summary.csv`, and `customer_segment_summary.csv`.

In Power BI Desktop, update the `pProjectRoot` parameter to the local project root folder, then refresh the report.

To regenerate the three sales summary CSV files, open PowerShell in the project root and run the scripts in this order:

```powershell
python .\python\13_monthly_sales_analysis.py
python .\python\14_regional_sales_analysis.py
python .\python\15_category_sales_analysis.py
```

These scripts process the source transaction dataset and write their respective CSV files to `data/processed/`. The RFM analysis script generates `customer_segment_summary.csv` separately.
