# Bangladesh Marketplace Intelligence
# Executive Business Recommendations Report

## 1. Executive Summary

This report combines three analytical modules to identify business opportunities in Bangladesh's e-commerce market:

1. Customer segmentation using RFM analysis.
2. Bengali customer-review sentiment analysis.
3. Courier and retail-network coverage research.

The objective is to convert analytical findings into practical recommendations for customer retention, revenue growth, customer experience, and logistics strategy.

## 2. Customer Segmentation Insights

The RFM analysis covers 999,949 customers across six segments.

| Segment | Customers | Share | Revenue Share |
|---|---:|---:|---:|
| Other | 456,925 | 45.69% | 35.40% |
| Potential Loyalists | 150,792 | 15.08% | 13.72% |
| Champions | 149,957 | 15.00% | 21.88% |
| Loyal Customers | 134,023 | 13.40% | 15.66% |
| At Risk | 83,519 | 8.35% | 11.85% |
| New Customers | 24,733 | 2.47% | 1.49% |

### Recommendations

- Investigate and subdivide the large Other segment.
- Protect Champions through VIP benefits and personalized campaigns.
- Reactivate At Risk customers through targeted win-back campaigns.
- Convert Potential Loyalists into repeat customers through loyalty incentives.

## 3. Bengali Customer Sentiment Insights

The sentiment model analyzed 12,981 Bengali e-commerce reviews.

| Predicted Sentiment | Reviews | Share |
|---|---:|---:|
| Neutral | 4,874 | 37.55% |
| Positive | 4,294 | 33.08% |
| Negative | 3,813 | 29.37% |

The improved sentiment model achieved:
- Test accuracy: 76.05%
- Macro F1-score: 0.76

### Recommendations

- Investigate recurring complaints in negative reviews.
- Monitor customer sentiment over time.
- Identify positive customer experiences worth reinforcing.
- Improve complaint resolution and customer support.

Note: Sentiment categories are machine-learning predictions, not manually verified labels.

## 4. Courier Network Intelligence

Five courier companies were included:

- Pathao Courier
- Steadfast Courier
- REDX
- eCourier
- Paperfly

All five report nationwide district coverage.

Additional reported upazila figures:
- Steadfast: 495
- REDX: 493 sub-districts
- Paperfly: 491

### Recommendations

- Verify delivery availability at district and upazila levels.
- Compare delivery success rates and return rates.
- Evaluate delivery speed and customer satisfaction.
- Select courier partners using measured performance rather than coverage claims alone.

Note: Coverage figures are company-reported and have not been independently verified.

## 5. Prioritized Business Action Plan

| Priority | Business Action | Suggested KPI |
|---|---|---|
| High | Subdivide Other customers | Conversion rate by subsegment |
| High | Reactivate At Risk customers | Reactivation rate |
| High | Retain Champions | Champion retention rate |
| High | Investigate negative feedback | Negative review share |
| Medium | Develop Potential Loyalists | Repeat purchase conversion |
| Medium | Evaluate courier partners | On-time delivery rate |

## 6. Measurement Framework

Recommended KPIs for future monitoring:

- Customer retention rate
- Customer reactivation rate
- Repeat purchase rate
- Average order value
- Revenue by customer segment
- Negative review percentage
- Sentiment distribution over time
- On-time delivery rate
- Delivery success rate
- Return-to-origin rate

## 7. Limitations

- The RFM dataset represents customer purchase behavior but does not establish causal relationships.
- Predicted sentiment is subject to classification errors.
- Review data has not been linked to individual RFM customers.
- Courier coverage information requires independent verification.
- Business recommendations should be tested using measurable campaign outcomes.

## 8. Conclusion

The combined analysis provides a foundation for data-driven marketplace decisions in Bangladesh.

Customer segmentation identifies retention and loyalty opportunities. Bengali sentiment analysis provides a way to monitor customer experience. Courier-network research supports further investigation of logistics coverage and delivery performance.

Together, these modules demonstrate how Python, Pandas, Scikit-learn, SQL, and Power BI can support practical marketplace intelligence.
