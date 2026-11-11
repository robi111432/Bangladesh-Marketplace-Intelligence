\# Bazar360 — Transaction Dataset Quality Audit



\## Dataset information



\- Dataset: GrocerySales10MDataset

\- File: transactions\_10M.csv

\- Format: CSV

\- Records: 10,000,000

\- Columns: 8

\- Transaction period: 1 January 2023 – 31 December 2023

\- Dataset nature: Synthetic transactions



\## Audit results



| Test | Result | Status |

|---|---:|---|

| Record count | 10,000,000 | Pass |

| Missing values | 0 | Pass |

| Duplicate transaction IDs | 0 | Pass |

| Invalid numeric values | 0 | Pass |

| Zero/negative quantities | 0 | Pass |

| Zero/negative prices | 0 | Pass |

| Invalid timestamps | 0 | Pass |

| Records outside 2023 | 0 | Pass |

| Unexpected categories | 0 | Pass |

| Unexpected regions | 0 | Pass |

| Blank category/region values | 0 | Pass |

| Category/region whitespace inconsistencies | 0 | Pass |



\## Expected categorical values



Categories: Books, Clothing, Electronics, Home, Toys.



Regions: Chittagong, Dhaka, Rajshahi, Sylhet.



\## Preliminary conclusion



The dataset passed the initial structural and basic data-quality checks.



No missing values, duplicate transaction IDs, invalid numeric values, invalid timestamps, unexpected categories, or unexpected regions were detected.



Further investigation is required into:

\- Extreme prices and quantities.

\- Transaction-level and customer-level consistency.

\- Whether price represents unit selling price.

\- Whether transaction IDs uniquely represent individual orders or transaction lines.

\- Timezone conventions.

\- Whether the data's synthetic distribution is representative of real retail activity.



No original records have been modified or deleted.



\## Important limitation



This is a synthetic dataset, not verified transaction data from a real Bangladeshi marketplace. Findings must be presented accordingly.



\## Price and Quantity Distribution Audit



\### Price

\- Minimum: 5

\- Maximum: 499

\- Mean: 251.93

\- Median: 252

\- 95th percentile: 475

\- 99th percentile: 495

\- Distinct price values: 495

\- Price frequencies are approximately uniform.



\### Quantity

\- Minimum: 1

\- Maximum: 4

\- Mean: 2.5

\- Median: 3

\- Distinct quantity values: 4

\- Each quantity value occurs approximately 25% of the time.



\### Analytical Observation

Price and quantity frequencies are unusually balanced. This suggests synthetic data generation rather than naturally occurring retail purchasing patterns.



Business conclusions based on price and quantity distributions must therefore be presented with this limitation.



\## Transaction Value and Price Definition



\### Verified from Official Dataset Description

\- Each row represents one product purchase by a user.

\- `price` represents unit price.

\- `quantity` represents units purchased.

\- `transaction\_id` is a unique transaction identifier.



\### Calculated Results

\- Total records: 10,000,000

\- Sum of unit prices: 2,519,270,213

\- Sum of price multiplied by quantity: 6,298,129,997

\- Average calculated gross sales value per row: 629.81



\### Business Metric Definition

Gross Sales Value = SUM(price \* quantity)



\### Important Limitations

\- Dataset currency is not specified in the description.

\- Discounts, taxes, cancellations and refunds have not been verified.

\- Gross Sales Value must not automatically be interpreted as net revenue.



\## Customer Behaviour Profiling



\### Customer Purchase Frequency

\- Unique customers: 999,949

\- Minimum records per customer: 1

\- Maximum records per customer: 29

\- Average records per customer: 10

\- Median records per customer: 10

\- Customers with one record: 474

\- Customers with multiple records: 999,475



\### Monthly Customer Activity

\- Average active months: 6.78

\- Minimum active months: 1

\- Maximum active months: 12

\- Customers active in one month: 703

\- Customers active in two or more months: 999,246

\- Customers active in six or more months: 773,875

\- Customers active in all twelve months: 1,018



\### Analytical Observation

Almost all customers appear in multiple calendar months.

The dataset has unusually regular customer activity patterns,

which reinforces the synthetic-data limitation.



Monthly activity is not equivalent to cohort retention.

A formal cohort analysis is still required.



\## Monthly Sales Analysis



\### Analysis Period

January 2023 to December 2023



\### Key Results

\- Highest gross sales month: March 2023

\- Highest gross sales value: 536,156,192

\- Lowest gross sales month: February 2023

\- Lowest gross sales value: 482,724,351

\- Difference: 53,431,841



\### Calculation

Gross Sales Value = SUM(price \* quantity)



\### Analytical Observations

\- Monthly record counts vary.

\- February has the lowest record count and gross sales value.

\- Several months have unusually similar record counts.

\- Possible synthetic data generation patterns should be considered.



\### Limitations

\- Currency is unspecified.

\- Monthly gross sales do not represent confirmed net revenue.

\- Seasonality cannot be established from one year of synthetic data.



\## Regional Sales Analysis



\### Regional Results



| Region | Records | Units Sold | Gross Sales |

|---|---:|---:|---:|

| Sylhet | 2,501,656 | 6,257,432 | 1,576,387,436 |

| Chittagong | 2,502,134 | 6,252,602 | 1,575,408,808 |

| Dhaka | 2,497,583 | 6,245,046 | 1,573,384,764 |

| Rajshahi | 2,498,627 | 6,247,319 | 1,572,948,989 |



\### Key Findings



\- Highest gross sales: Sylhet

\- Lowest gross sales: Rajshahi

\- Difference: 3,438,447

\- Regional sales values are very similar.



\### Analytical Limitations



\- The dataset is synthetic.

\- Regional sales differences should not be treated as evidence of actual Bangladesh market performance.

\- Similar regional record counts may reflect the dataset generation process.

\- Currency is unspecified.



\## Product Category Sales Analysis



\### Category Results



| Category | Records | Units Sold | Gross Sales |

|---|---:|---:|---:|

| Toys | 2,000,187 | 5,002,020 | 1,260,334,637 |

| Clothing | 2,000,352 | 5,001,195 | 1,260,105,645 |

| Books | 2,000,416 | 5,000,169 | 1,259,592,309 |

| Electronics | 1,999,493 | 5,000,249 | 1,259,568,746 |

| Home | 1,999,552 | 4,998,766 | 1,258,528,660 |



\### Key Findings



\- Highest gross sales category: Toys

\- Lowest gross sales category: Home

\- Difference: 1,805,977

\- Average price per record is approximately 252 across categories.

\- Record counts and sales values are remarkably similar.



\### Analytical Limitations



\- The dataset is synthetic.

\- Balanced category distributions may reflect the data generation process.

\- Average price per record is not average order value.

\- Currency is unspecified.





