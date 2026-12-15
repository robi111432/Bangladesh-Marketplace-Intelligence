# Data Sources and Attribution

## 1. GrocerySales10MDataset

- Dataset title: GrocerySales10MDataset
- Contributor: Mohammed Borhan Uddin
- Repository: Mendeley Data
- Version: 1
- Publication date: 14 January 2026
- DOI: 10.17632/9jvxzmwby5.1
- Source: https://data.mendeley.com/datasets/9jvxzmwby5/1
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0)
- Local archive: data/raw/transactions/GrocerySales10MDataset.zip
- Expected extracted file: data/raw/transactions/extracted/transactions_10M.csv
- Description: 10 million synthetic transaction records covering 2023.
- Usage: Transaction quality audits, sales analysis, customer RFM analysis, and business intelligence.

Suggested citation:

Uddin, Mohammed Borhan (2026), "GrocerySales10MDataset",
Mendeley Data, Version 1, DOI: 10.17632/9jvxzmwby5.1.

## 2. BECS - Bangla E-Commerce Sentiment

- Dataset title: BECS: A dataset for multi-class sentiment analysis of Bangla e-commerce reviews
- Contributors: Md. Abdul Amin, Habiba Begum, Md Jalal Uddin Chowdhury
- Repository: Mendeley Data
- Version: 1
- Publication date: 9 February 2026
- DOI: 10.17632/93r2cxvbdx.1
- Source: https://data.mendeley.com/datasets/93r2cxvbdx/1
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0)
- Local file: data/raw/reviews/BECS A dataset for multi-class sentiment analysis/BECS Dataset.csv
- Description: 15,584 Bangla reviews with manually assigned positive, negative, or neutral sentiment labels.
- Usage: Bengali sentiment preprocessing, model training, evaluation, and prediction.

Suggested citation:

Amin, Md. Abdul; Begum, Habiba; Chowdhury, Md Jalal Uddin (2026),
"BECS: A dataset for multi-class sentiment analysis of Bangla e-commerce reviews",
Mendeley Data, Version 1, DOI: 10.17632/93r2cxvbdx.1.

## Data Availability and Reproduction

Raw datasets are excluded from this Git repository because of their file sizes.

To reproduce the analyses:

1. Download GrocerySales10MDataset from its Mendeley Data record.
2. Place the ZIP archive in data/raw/transactions/.
3. Extract the transaction CSV into data/raw/transactions/extracted/ using the expected filename documented above.
4. Download the BECS dataset from its Mendeley Data record.
5. Place BECS Dataset.csv in the documented BECS folder under data/raw/reviews/.
6. Run the relevant project scripts from the project root directory.

Processed CSV outputs and model artifacts are excluded according to the project's .gitignore rules where applicable. Generated reports and visualizations are retained as project outputs.

## Attribution and Licensing

Both datasets are identified as CC BY 4.0 on their Mendeley Data records.

Users should retain appropriate attribution, provide the licence reference, indicate modifications where applicable, and consult the original records for complete licence terms before redistributing dataset files.

