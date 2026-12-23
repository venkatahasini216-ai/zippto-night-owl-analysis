# Zippto Night Owl – Late-Night Order Business Analysis

## Project Overview

This project analyzes late-night food delivery orders to understand whether late-night operations are profitable or loss-making.

Using Python and Pandas, the analysis examines order trends, revenue, contribution margins, delivery performance, refunds, customer repeat behavior, and the impact of a free-delivery experiment.

## Problem Statement

The objective is to evaluate the business performance of late-night orders (00:00–04:00 IST) compared with daytime orders and identify opportunities to improve profitability.

## Tools and Technologies

- Python
- Pandas
- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Business Analytics

## Dataset

The project uses the following input files:

- `orders.csv` – Order-level transaction data.
- `customers.csv` – Customer information.
- `experiment_assignment.csv` – Free-delivery experiment groups.
- `stores.csv` – Store information.
- `cost_rider_by_hour.csv` – Rider costs by hour.
- `cost_sheet.json` – Business cost and margin assumptions.
- `questions.md` – Project business questions.

## Data Cleaning and Preprocessing

The following steps were performed:

1. Explored the raw datasets and checked data quality.
2. Identified and removed test orders.
3. Detected exact and repeated order IDs.
4. Investigated duplicate records across source systems.
5. Standardized timestamps to Indian Standard Time (IST).
6. Standardized city names and spelling variations.
7. Consolidated duplicate order records.
8. Prepared cleaned data for business analysis.

## Business Analysis and Results

The analysis addresses 12 business questions.

| No. | Metric | Result |
|---|---|---|
| 1 | Total delivered orders | 316,981 |
| 2 | Highest net GMV city | Bengaluru – ₹32,123,771.74 |
| 3 | Night order share | 16.89% |
| 4 | Day AOV | ₹575.30 |
| 4 | Night AOV | ₹475.08 |
| 5 | Day on-time delivery | 66.58% |
| 5 | Night on-time delivery | 80.31% |
| 6 | Day contribution margin/order | ₹94.88 |
| 6 | Night contribution margin/order | -₹25.62 |
| 7 | Most negative night CM city | Hyderabad – -₹56.49/order |
| 8 | Night repeat rate | 85.72% |
| 9 | Day refund rate | 1.81% |
| 9 | Night refund rate | 2.72% |
| 10 | Duplicate order rows removed | 3,685 |
| 11 | Raw rows with UTC timestamps | 102,224 |
| 12 | Free-delivery experiment lift | 14.85% |

### Net GMV by City

| City | Net GMV |
|---|---:|
| Bengaluru | ₹32,123,771.74 |
| Mumbai | ₹29,164,027.49 |
| Gurugram | ₹17,017,372.66 |
| Hyderabad | ₹16,815,852.52 |

### Experiment Analysis

The free-delivery experiment compared night orders per assigned customer:

- Free-delivery group: 0.7467 night orders per assigned user.
- Control group: 0.6501 night orders per assigned user.
- Observed lift: 14.85%.

## Key Business Insights

1. Night orders have a negative contribution margin per order, while day orders have a positive contribution margin.
2. Night orders have a lower average order value than daytime orders.
3. Hyderabad has the most negative night contribution margin per order.
4. Night customers show a high repeat rate.
5. Night refund rates are higher than daytime refund rates.
6. The free-delivery group recorded a higher number of night orders per assigned user than the control group.

## Project Structure

```text
Zippto-Night-Owl/
│
├── final_analysis.py
├── prepare_data.py
├── build_ist_data.py
├── consolidate_orders.py
├── data_quality.py
├── explore_data.py
├── duplicate_check.py
├── duplicate_details.py
├── duplicate_source_check.py
├── conflict_columns.py
├── remove_exact_duplicates.py
├── timezone_check.py
├── timezone_compare.py
├── timezone_standardize.py
│
├── orders.csv
├── customers.csv
├── experiment_assignment.csv
├── stores.csv
├── cost_rider_by_hour.csv
├── cost_sheet.json
├── questions.md
│
├── requirements.txt
└── README.md
```

## How to Run the Project

1. Install Python.
2. Clone or download the repository.
3. Install the required package:

```bash
pip install -r requirements.txt
```

4. Keep the required input datasets in the project folder.
5. Run the main analysis:

```bash
python final_analysis.py
```

The script processes the datasets and displays the results for all 12 business questions.

## Conclusion

The analysis indicates that late-night operations are currently loss-making on a contribution-margin-per-order basis, despite strong repeat customer behavior and better on-time delivery performance. The findings can help identify opportunities to improve late-night pricing, delivery costs, and operational efficiency.

---

**Project:** Zippto Night Owl – Business Analytics  
**Language:** Python  
**Libraries:** Pandas

