# Bangladesh Marketplace Intelligence

## Project Overview

Bangladesh Marketplace Intelligence is an end-to-end data analytics portfolio project focused on understanding customer behavior, Bengali customer sentiment, and retail delivery networks in Bangladesh.

The project combines Python, Pandas, SQL, and Power BI to transform raw marketplace data into actionable business insights and recommendations.

## Project Objectives

- Analyze customer purchasing behavior using RFM segmentation.
- Classify Bengali e-commerce reviews into positive, neutral, and negative sentiment.
- Compare reported coverage information from major courier companies in Bangladesh.
- Develop data-driven business recommendations.
- Present findings through analytical reports and interactive dashboards.

## Technology Stack

- **Python:** Data analysis and machine learning
- **Pandas:** Data cleaning and manipulation
- **Scikit-learn:** Bengali sentiment classification
- **Matplotlib:** Data visualization
- **PostgreSQL / SQL:** Database analysis
- **Power BI:** Interactive dashboards
- **Visual Studio Code:** Development environment

## Project Modules

### 1. Customer Segmentation Analysis

Analyzed approximately one million customer records using Recency, Frequency, and Monetary (RFM) analysis.

Six customer segments were identified:

- Champions
- Loyal Customers
- Potential Loyalists
- At Risk
- New Customers
- Other

### 2. Bengali Customer Sentiment Analysis

Analyzed 15,584 original Bengali e-commerce reviews.

After removing duplicate review-label pairs and excluding conflicting labels, 12,981 reviews were retained for model development.

A combined word-level and character-level TF-IDF model with Logistic Regression achieved:

- **Test accuracy:** 76.05%
- **Macro F1-score:** 0.76

### 3. Retail Network Intelligence

Compared reported delivery coverage information for five courier companies:

- Pathao Courier
- Steadfast Courier
- REDX
- eCourier
- Paperfly

Coverage figures are treated as company-reported information and have not been independently verified.

### 4. Business Recommendations

Combined customer segmentation, sentiment analysis, and courier coverage findings to develop prioritized recommendations and measurable business KPIs.

## Business Value

The project demonstrates how marketplace data can support:

- Customer retention and win-back campaigns
- Customer loyalty programs
- Customer experience improvement
- Delivery partner evaluation
- Data-driven marketing and business decisions

## Project Status

Core analytical modules and business recommendations have been completed. Further documentation, database integration, and final portfolio preparation are ongoing.