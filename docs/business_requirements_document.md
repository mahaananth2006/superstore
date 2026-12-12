# Business Requirements Document (BRD)

## 1. Project Title
**Superstore Sales & Profit Data Analysis**  
*(Domain: Retail & Commercial Sales Analytics — adapted per user confirmation to match the uploaded `SampleSuperstore.csv` dataset)*

---

## 2. Project Overview
This project delivers an end-to-end **Superstore Sales & Profit Data Analysis** solution that transforms raw transactional line-item data ([SampleSuperstore.csv](file:///c:/Users/MAHAANANTH/Desktop/data%20analysis/samplesuperstore/SampleSuperstore.csv)) into structured business insights, an automated data preprocessing pipeline, a modular Python/Flask REST API backend, an interactive web dashboard (HTML, CSS, JavaScript, Chart.js), and executive reporting.

The workflow follows a structured 9-milestone lifecycle: Business Requirements Definition, Dataset Understanding, Data Preprocessing & Cleaning, Backend API Development, Exploratory Data Analysis (EDA), Interactive Dashboard Development, Business Analysis, Technical/Flow Documentation, and Final Report Generation.

---

## 3. Business Overview
In multi-category retail operations, strong top-line revenue (`Sales`) does not guarantee healthy bottom-line profitability (`Profit`). Line-item discounts (`Discount`), shipping service levels (`Ship Mode`), product mix (`Category` / `Sub-Category`), customer types (`Segment`), and regional cost/pricing variations (`Region` / `State` / `City`) can create pockets of severe margin erosion—including transactions that generate negative profit despite high sales volume.

Stakeholders need a reliable, data-driven analytics platform to measure overall commercial performance, diagnose where and under what conditions losses occur, and support targeted pricing, discounting, and assortment decisions.

---

## 4. Project Objectives
1. **Audit & Prepare Raw Data:** Perform systematic data quality checks, cleaning, standardization, and validation on `SampleSuperstore.csv` using Python and Pandas, producing a separate cleaned dataset.
2. **Analyze Revenue & Profitability Drivers:** Conduct statistical and visual Exploratory Data Analysis (EDA) across all actual dataset dimensions (`Category`, `Sub-Category`, `Segment`, `Region`, `State`, `City`, `Ship Mode`, `Discount`, `Quantity`).
3. **Diagnose Profit Erosion:** Quantify the prevalence and concentration of negative-profit transactions and examine how `Discount`, `Quantity`, `Ship Mode`, and product/geographic mix associate with `Profit` (strictly distinguishing correlation from causation).
4. **Build Modular Backend & APIs:** Implement a clean, reusable Python backend (`preprocessing/` and `analysis/` modules) exposed via Flask API endpoints with proper error handling.
5. **Deliver an Interactive Dashboard:** Create a responsive People/Retail Analytics web dashboard using HTML, CSS, JavaScript, and Chart.js powered dynamically by live backend API responses (zero hardcoded values).
6. **Produce Actionable Business Recommendations & Documentation:** Translate verified analytical findings into business recommendations, function-level docs, data connectivity docs, data flow docs, and a final analytical report.

---

## 5. Business Requirements

| ID | Requirement | Description |
| :--- | :--- | :--- |
| **BR-01** | **Dataset Verification & Profiling** | Load `SampleSuperstore.csv` with Python/Pandas, inspect schema, record counts, data types, missing values, duplicates, and unique categories without assuming unverified fields. |
| **BR-02** | **Automated Data Preprocessing** | Implement modular scripts for quality checks, missing-value handling, duplicate resolution, standardization, derived analytical features (e.g., profit margin, loss flag), and raw-vs-cleaned validation. |
| **BR-03** | **Exploratory & Statistical Analysis** | Generate reproducible statistical summaries and Matplotlib/Seaborn visualizations covering overall performance, category/sub-category, geography, customer segment, shipping mode, quantity, and discount relationships. |
| **BR-04** | **Flask REST API Backend** | Separate preprocessing and analytical logic; expose filtered KPIs, chart-ready aggregations, and filter option metadata via JSON REST endpoints with structured error handling. |
| **BR-05** | **Interactive Web Dashboard** | Build a dynamic HTML/CSS/JS + Chart.js dashboard displaying KPI cards, multiple interactive charts, and working multi-select/dropdown filters synced with Flask APIs. |
| **BR-06** | **Evidence-Based Business Insights** | Document every business question with exact columns used, analytical method, observed numerical results, interpretation (avoiding unsupported causal claims), and recommended actions. |
| **BR-07** | **Complete Project Documentation** | Maintain a BRD, Function-Level Documentation, Data Connectivity Documentation, Data Flow Documentation, EDA Report, and Final Data Analysis Report. |

---

## 6. Scope of the Project

### In Scope
- Analysis of the actual uploaded dataset: `samplesuperstore/SampleSuperstore.csv` (**9,994 data rows**, **13 columns**).
- Python/Pandas dataset profiling, cleaning, standardization, transformation, and validation.
- Exploratory Data Analysis using Python, NumPy, Pandas, Matplotlib, and Seaborn.
- Modular Flask backend (`backend/`) and interactive frontend dashboard (`frontend/`) in separate directories.
- Comprehensive project documentation and final executive report grounded strictly in observed dataset results.

### Out of Scope (Constraint-Driven by Actual Dataset Schema)
- **Time-Series / Trend Forecasting:** The uploaded dataset contains no order date or ship date columns; temporal trend analysis is excluded.
- **Customer Churn / Cohort Retention:** The uploaded dataset contains no `Customer ID` or `Order ID` columns; customer-level repeat purchase or churn tracking is excluded.
- **Employee Attrition Analysis:** Excluded per user confirmation because the uploaded file contains retail Superstore transaction records rather than HR/employee records.
- **Live Transactional Write-Back:** The application is an analytical and decision-support system, not an order-management or ERP system.

---

## 7. Dataset Description
- **File Path:** `samplesuperstore/SampleSuperstore.csv`
- **Format:** Comma-Separated Values (CSV, UTF-8)
- **Record Count:** 9,994 data rows (9,995 lines including header)
- **Column Count:** 13 columns

| # | Column Name | Observed Nature | Description |
| :-: | :--- | :--- | :--- |
| 1 | `Ship Mode` | Categorical | Shipping service tier used for the line item (e.g., `Second Class`, `Standard Class`). |
| 2 | `Segment` | Categorical | Customer market segment (e.g., `Consumer`, `Corporate`). |
| 3 | `Country` | Categorical | Country of the transaction/delivery (e.g., `United States`). |
| 4 | `City` | Categorical / Geographic | Destination city for the transaction. |
| 5 | `State` | Categorical / Geographic | Destination state for the transaction. |
| 6 | `Postal Code` | Numeric / Identifier | Destination postal/ZIP code (e.g., `42420`, `90036`). |
| 7 | `Region` | Categorical / Geographic | Broad geographic sales region (e.g., `South`, `West`). |
| 8 | `Category` | Categorical | High-level product category (e.g., `Furniture`, `Office Supplies`, `Technology`). |
| 9 | `Sub-Category` | Categorical | Granular product sub-category (e.g., `Bookcases`, `Chairs`, `Tables`, `Phones`, `Binders`). |
| 10 | `Sales` | Numerical (Continuous) | Monetary sales revenue for the line item. |
| 11 | `Quantity` | Numerical (Discrete) | Number of units sold in the line item. |
| 12 | `Discount` | Numerical (Continuous) | Discount fraction applied to the line item (e.g., `0`, `0.2`, `0.45`). |
| 13 | `Profit` | Numerical (Continuous) | Net profit or loss generated by the line item (can be negative, e.g., `-383.031`). |

*(Exact data types, missing value counts, unique counts, and descriptive statistics will be formally verified in Milestone 02.)*

---

## 8. Business Problems
Based on the structure and initial inspection of `SampleSuperstore.csv`, the organization faces the following core analytical business problems:

1. **Profitability Leakage & Loss-Making Transactions:** Certain line items incur substantial negative profit (e.g., `-383.031` observed in the initial rows) despite generating significant sales (`957.5775`). Leadership lacks visibility into how widespread these losses are and where they concentrate.
2. **Discount Margin Erosion:** Discounts are applied unevenly across orders and product lines, potentially driving volume at the expense of net profitability when discount rates exceed product margin thresholds.
3. **Uneven Category & Sub-Category Performance:** High-revenue product categories or sub-categories may contribute disproportionately low or even negative net profit compared to lower-volume, higher-margin lines.
4. **Geographic Revenue vs. Profit Imbalance:** Regional, state, and city markets may exhibit strong sales demand alongside poor profit margins due to local discounting or product/shipping mix.
5. **Segment & Shipping Tier Profitability Gaps:** Differences in `Segment` purchasing behavior and `Ship Mode` usage may create hidden profitability differences that need to be quantified before adjusting pricing or fulfillment policies.

---

## 9. Business Questions
All business questions below map directly to the 13 actual columns in `SampleSuperstore.csv`:

1. **Overall Commercial Health:** What are the total `Sales`, total `Profit`, overall profit margin (`Profit / Sales`), total `Quantity` sold, average `Discount`, and percentage of loss-making transactions (`Profit < 0`)?
2. **Category & Sub-Category Performance:** Which `Category` and `Sub-Category` items generate the highest and lowest `Sales`, `Profit`, and profit margins?
3. **Loss-Making Sub-Categories:** Which `Sub-Category` groups record net negative `Profit` or the highest rate of loss-making transactions?
4. **Discount Impact on Profitability:** How do `Profit` and profit margin vary across `Discount` levels/tiers, and at what discount levels do transactions become predominantly unprofitable?
5. **Discount Interaction by Category:** Does the relationship between `Discount` and `Profit` differ across `Furniture`, `Office Supplies`, and `Technology` (and their `Sub-Category` lines)?
6. **Geographic Performance (`Region`, `State`, `City`):** Which `Region` and `State` markets drive the highest and lowest `Sales` and `Profit`? Which specific `State` and `City` markets experience net losses?
7. **Customer `Segment` Comparison:** How do customer segments compare in terms of transaction share, `Sales`, `Profit`, profit margin, `Quantity`, and average `Discount`?
8. **`Ship Mode` Patterns:** How are `Ship Mode` options distributed across transactions, and do `Sales`, `Profit`, profit margin, or `Discount` differ across shipping modes?
9. **`Quantity` & Order Size:** How does `Quantity` per line item relate to `Sales`, `Discount`, and `Profit`?
10. **High-Risk Loss Combinations:** Which multi-dimensional combinations (e.g., `Region` × `Category`/`Sub-Category` × `Discount` tier) account for the largest share of cumulative financial losses?

---

## 10. Expected Business Outcomes
1. **Targeted Discount Guardrails:** Establish evidence-based thresholds identifying where `Discount` levels correlate with negative `Profit`, enabling tighter promotional controls.
2. **Assortment & Pricing Optimization:** Highlight unprofitable `Sub-Category` lines and high-margin growth areas to guide catalog, pricing, and bundling strategies.
3. **Regional Strategy Alignment:** Pinpoint underperforming `Region`, `State`, and `City` markets to tailor regional pricing, promotions, or fulfillment reviews.
4. **Self-Service Decision Support:** Empower stakeholders with a dynamic, filterable web dashboard backed by verified backend calculations rather than static spreadsheets.
5. **Reproducible Analytics Foundation:** Provide clean, modular Python code and full documentation so future datasets with the same schema can be processed and analyzed consistently.

