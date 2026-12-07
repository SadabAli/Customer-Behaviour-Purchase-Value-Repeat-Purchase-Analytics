# Customer Behaviour, Purchase Value & Repeat-Purchase Analytics

## Project Overview

This project analyzes the original **Open E-commerce 1.0 – Amazon Purchase Histories** dataset to understand customer purchasing behaviour, observed purchase value, product and category performance, purchasing trends, repeat-purchase patterns, and customer segments.

The project follows an end-to-end data analytics workflow using **Python, PostgreSQL, and Power BI**. It includes data preparation, data quality checks, database loading, analytical measures, and an interactive two-page dashboard.

## Dataset

**Source:** Open E-commerce 1.0 – Amazon Purchase Histories  
**Repository:** [Harvard Dataverse – DOI 10.7910/DVN/YGLYDY](https://doi.org/10.7910/DVN/YGLYDY)

The original dataset files used in this project:

- `amazon-purchases.csv` – purchase date, unit price, quantity, shipping state, product title, product code, category, and Survey ResponseID.
- `survey.csv` – respondent survey information linked through Survey ResponseID.
- `fields.csv` – field descriptions and reference information.

The purchase dataset contains **1,850,717 purchase records** and spans **1 January 2018 to 15 August 2024**. The data includes 5,027 distinct respondent accounts identified by Survey ResponseID.

## Business Questions

The analysis focuses on these questions:

1. **Customer Purchasing Behaviour:** How do respondent accounts differ in purchase frequency, quantity, and spending patterns?
2. **Customer Spending:** Which respondent accounts contribute the highest observed purchase value, and how is spending distributed across accounts?
3. **Product Performance:** Which products and categories have the highest purchase activity and observed purchase value?
4. **Purchasing Trends:** How do purchase activity and observed purchase value change across monthly and yearly periods?
5. **Repeat-Purchase Behaviour:** How many accounts have purchases recorded on multiple distinct dates compared with one date, and how much observed purchase value is associated with each group?
6. **Customer Segmentation:** What meaningful groups can be identified using recency, purchase frequency, and observed spending?

## Tools & Technologies

- **Python:** Data preparation and analysis
- **Pandas:** Data cleaning, transformation, grouping, and aggregation
- **PostgreSQL:** Database tables and storage
- **Power BI:** Data modelling, interactive reports, and visual analysis
- **DAX:** Measures for KPIs, purchase activity, purchase value, and customer analysis

## Project Workflow

### 1. Data Preparation with Python

- Inspected the source files, column types, missing values, and data quality.
- Converted purchase dates and numeric fields to appropriate data types.
- Replaced missing descriptive values with `Unknown` where appropriate.
- Checked core purchase fields for invalid or non-positive values.
- Calculated **Purchase Value** as `Purchase Price Per Unit × Quantity`.
- Retained exact duplicate rows because the dataset does not provide a unique transaction identifier to establish that they are erroneous.
- Created customer-level summary and RFM profile datasets.

### 2. PostgreSQL

- Created the `ecommerce_analytics` database.
- Loaded the prepared purchase records into `amazon_purchases`.
- Loaded respondent-level summaries and RFM attributes into `customer_profiles`.
- Verified the imported row counts.

### 3. Power BI

- Connected Power BI to PostgreSQL.
- Created relationships between the purchase records, customer profiles, and date table.
- Created DAX measures for purchase value, purchase records, quantity, respondent accounts, averages, and RFM analysis.
- Built interactive report pages with KPI cards, charts, tables, and slicers.

## Key Findings

- The purchase dataset contains **1,850,717 purchase records** and **5,027 respondent accounts**.
- **5,024 accounts** have purchases recorded on multiple distinct dates, while **3 accounts** have a purchase recorded on only one distinct date.
- The RFM analysis covers **1 January 2018 to 22 March 2023**, using **23 March 2023** as the reference date. It includes **5,026 respondent accounts**.
- RFM segment distribution:
  - **Lower RFM:** 1,344 accounts (26.74%)
  - **Middle RFM:** 1,420 accounts (28.25%)
  - **Higher RFM:** 2,262 accounts (45.01%)
- The Higher RFM segment contributed approximately **79.78% of observed purchase value** within the RFM analysis period.

## Power BI Dashboard

The report is organised into two pages:

### Page 1 – Purchase & Product Performance

- Purchase value, purchase records, quantity, respondent account, and average purchase value KPIs
- Monthly and yearly purchasing trends
- Product and category performance analysis
- Date, category, and shipping-state slicers

### Page 2 – Customer Behaviour & Segmentation

- Customer purchasing behaviour scatter chart
- Customer spending distribution histogram
- Top customer accounts by observed purchase value
- Purchase-date behaviour summary
- RFM segment distribution and observed purchase value
- RFM segment profile table and slicer

## Important Data Limitations

- **Observed purchase value is not Amazon revenue.** It is calculated from the purchase price per unit multiplied by quantity in the available purchase-history data.
- **Purchase records are not confirmed orders.** The source does not contain a unique order or transaction ID, so record counts should not be described as order counts.
- **Respondent accounts are not verified individual customers.** Survey ResponseID is used as an account/respondent-level identifier and may not represent one unique person.
- **Repeat-purchase behaviour is date-based.** Multiple distinct purchase dates are used as a proxy; the data does not confirm that each date represents a separate order.
- **Recent-year coverage is incomplete.** Records after 22 March 2023 are sparse, and 2024 has only one purchase record. Later-period declines should not be interpreted as confirmed changes in purchasing behaviour.
- **RFM uses a defined analysis period.** The RFM calculation ends on 22 March 2023, with 23 March 2023 as its reference date, to avoid allowing the sparse later records to distort recency and segment comparisons.

## Repository Contents

The repository contains the project files, data preparation work, and analysis materials. Refer to the folders and notebooks in the repository for the implementation details.

## Author

**Mir Sadab Ali**  
