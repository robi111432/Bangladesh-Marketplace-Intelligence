# Bangladesh Marketplace Intelligence
# Executive Business Recommendations Report

## 1. Executive Summary

This report combines three analytical modules to demonstrate how data analytics can support decision-making in Bangladesh's e-commerce sector:

1. Customer segmentation using RFM analysis on a synthetic dataset.
2. Bengali customer-review sentiment classification.
3. Courier and retail-network coverage research.

The objective is to demonstrate practical analytical methods for investigating customer retention, customer experience, and logistics strategy.

**Data interpretation:** The RFM dataset is synthetic and does not represent verified customer transactions or actual Bangladesh marketplace revenue. Sentiment categories are machine-learning predictions. Courier coverage figures are based on company-reported information and have not been independently verified.

## 2. Customer Segmentation Insights

The RFM analysis contains 999,949 synthetic customer records across six analytical segments.

The dataset represents simulated customer transaction patterns for demonstrating RFM segmentation methodology. Transaction records are not verified orders, and monetary values have no confirmed currency.

| Segment | Records | Share of Records | Share of Synthetic Gross Sales Value |
|---|---:|---:|---:|
| Other | 456,925 | 45.69% | 35.40% |
| Potential Loyalists | 150,792 | 15.08% | 13.72% |
| Champions | 149,957 | 15.00% | 21.88% |
| Loyal Customers | 134,023 | 13.40% | 15.66% |
| At Risk | 83,519 | 8.35% | 11.85% |
| New Customers | 24,733 | 2.47% | 1.49% |

### Analytical Recommendations

- Investigate and subdivide the large Other segment.
- Explore VIP-style engagement strategies for the Champions segment.
- Design hypothetical win-back campaigns for the At Risk segment.
- Explore loyalty incentives to encourage repeat activity among Potential Loyalists.
- Validate these strategies against real customer and transaction data before operational implementation.

**Important limitation:** Segment sizes and synthetic gross sales shares are analytical outputs from simulated data. They must not be interpreted as actual customer counts, revenue contributions, or verified market behavior in Bangladesh. Monetary values are not confirmed to be BDT.

## 3. Bengali Customer Sentiment Insights

The sentiment analysis used 12,981 prepared Bengali e-commerce reviews.

| Predicted Sentiment | Reviews | Share |
|---|---:|---:|
| Neutral | 4,874 | 37.55% |
| Positive | 4,294 | 33.08% |
| Negative | 3,813 | 29.37% |

The improved sentiment classification model achieved:

- **Test accuracy:** 76.05%
- **Macro F1-score:** 0.76

The model combines word-level and character-level TF-IDF features with Logistic Regression.

### Recommendations

- Investigate recurring complaint themes in negative reviews.
- Monitor predicted sentiment distributions over time.
- Identify positive customer experiences worth reinforcing.
- Explore improvements to complaint resolution and customer support.
- Use human review to validate important or high-impact classifications.

**Important limitations:**

- Sentiment categories are machine-learning predictions, not manually verified opinions.
- The model has not undergone independent external validation.
- Informal Bengali language, spelling variation, sarcasm, and context-dependent expressions can affect classification.
- Review records have not been linked to individual RFM records.

## 4. Courier Network Intelligence

Five courier companies were included in the coverage research:

- Pathao Courier
- Steadfast Courier
- REDX
- eCourier
- Paperfly

All five report nationwide district coverage.

Additional reported upazila or sub-district figures include:

- Steadfast: 495
- REDX: 493
- Paperfly: 491

### Recommendations

- Verify delivery availability at district and upazila levels.
- Compare delivery success rates and return rates using actual operational records.
- Evaluate delivery speed and customer satisfaction.
- Select courier partners using measured performance rather than coverage claims alone.

**Important limitation:** Coverage figures are company-reported and have not been independently verified. Reported geographic coverage does not establish actual delivery performance, service quality, or availability at every address.

## 5. Prioritized Business Action Plan

The following actions are proposed analytical use cases, not proven business interventions.

| Priority | Proposed Business Action | Suggested KPI |
|---|---|---|
| High | Subdivide the Other segment | Conversion rate by subsegment |
| High | Test win-back strategies for At Risk customers | Reactivation rate |
| High | Test retention initiatives for Champions | Champion retention rate |
| High | Investigate negative feedback themes | Negative review share |
| Medium | Develop Potential Loyalists | Repeat purchase conversion |
| Medium | Evaluate courier partners | On-time delivery rate |

These KPIs should be calculated using verified operational data before being used to assess actual business performance.

## 6. Measurement Framework

Recommended KPIs for future real-world implementation:

- Customer retention rate
- Customer reactivation rate
- Repeat purchase rate
- Average order value
- Gross sales value contribution by customer segment (requires verified transaction data)
- Negative review percentage
- Sentiment distribution over time
- On-time delivery rate
- Delivery success rate
- Return-to-origin rate

## 7. Limitations

1. **Synthetic RFM data:** The 999,949 customer records are synthetic. Transaction records are not verified orders, and monetary values have no confirmed currency.
2. **Analytical segmentation:** RFM segments are classifications based on predefined scoring rules, not verified predictions of future customer behavior.
3. **Sentiment classification:** Model predictions are subject to classification errors and have not undergone independent external validation.
4. **No customer-level linkage:** Bengali review records have not been linked to individual RFM records.
5. **Courier coverage:** Geographic coverage figures are company-reported and require independent verification.
6. **No causal evidence:** The analysis does not establish that the proposed campaigns or operational changes will improve business outcomes.
7. **Business validation:** Recommendations should be tested using verified business data and measurable campaign outcomes.

## 8. Conclusion

This project demonstrates how Python, Pandas, Scikit-learn, and Power BI can support marketplace intelligence workflows.

The RFM module demonstrates customer segmentation using synthetic data. Bengali sentiment classification demonstrates how machine learning can help organize customer feedback. Courier-network research provides a starting point for investigating logistics coverage and partner evaluation.

Together, these modules provide a foundation for further analytics development. Real-world business decisions require validation using verified customer, transaction, review, and delivery data.

## 9. Technology Stack

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression
- Matplotlib
- Power BI
- Visual Studio Code

Implementation note: SQL/PostgreSQL is not currently implemented in this project. The analysis is performed using Python and Pandas, with Power BI used for visualization.