# 🌙 Zippto Night Owl – Late-Night Order Business Analysis

### Evaluating the Profitability of Late-Night Food Delivery Operations Using Python

## 📌 Project Overview

Zippto Night Owl is a business analytics project that investigates whether late-night food delivery operations are profitable or loss-making.

The project analyzes order transactions, customer behavior, delivery performance, refunds, contribution margins, and a free-delivery experiment to identify business opportunities and operational challenges.

The analysis focuses on comparing late-night orders (12:00 AM – 4:00 AM IST) with daytime orders.

## 🎯 Problem Statement

Late-night food delivery may generate additional orders but can also involve higher operational costs.

The objective is to:
- Evaluate late-night business profitability.
- Compare daytime and nighttime order performance.
- Identify cities with negative contribution margins.
- Understand customer repeat behavior and refund patterns.
- Evaluate the observed impact of a free-delivery experiment.
- Provide data-driven business recommendations.

## 🛠️ Tools and Technologies

- **Programming Language:** Python
- **Library:** Pandas
- **Concepts:** Data Cleaning, Data Preprocessing, Exploratory Data Analysis (EDA), Business Analytics
- **Version Control:** Git and GitHub

## 📂 Dataset Description

The project uses the following datasets:

| Dataset | Description |
|---|---|
| orders.csv | Order-level transaction data |
| customers.csv | Customer information |
| experiment_assignment.csv | Free-delivery experiment groups |
| stores.csv | Store information |
| cost_rider_by_hour.csv | Rider costs by hour |
| cost_sheet.json | Business cost and margin assumptions |

## ⚙️ Data Cleaning and Preprocessing

The following steps were performed:

1. Explored raw datasets and checked data quality.
2. Identified and removed test orders.
3. Detected exact and repeated order IDs.
4. Investigated duplicate records across source systems.
5. Standardized timestamps to Indian Standard Time (IST).
6. Standardized city names and spelling variations.
7. Consolidated duplicate order records.
8. Prepared cleaned datasets for business analysis.

## 📊 Business Analysis and Key Results

The project addresses 12 business questions covering operational performance, profitability, customer behavior, data quality, and experimentation.

| Metric | Day | Night |
|---|---:|---:|
| Average Order Value | ₹575.30 | ₹475.08 |
| On-Time Delivery | 66.58% | 80.31% |
| Contribution Margin / Order | ₹94.88 | -₹25.62 |
| Refund Rate | 1.81% | 2.72% |

### Overall Business Findings

| Metric | Result |
|---|---:|
| Total Delivered Orders | 316,981 |
| Night Order Share | 16.89% |
| Highest Net GMV City | Bengaluru |
| Night Repeat Rate | 85.72% |
| Duplicate Order Rows Removed | 3,685 |
| Raw Rows with UTC Timestamps | 102,224 |

### Net GMV by City

| City | Net GMV |
|---|---:|
| Bengaluru | ₹32,123,771.74 |
| Mumbai | ₹29,164,027.49 |
| Gurugram | ₹17,017,372.66 |
| Hyderabad | ₹16,815,852.52 |

### Free-Delivery Experiment Analysis

The experiment compared
| Experiment Group | Night Orders per Assigned Customer |
|---|---:|
| Free Delivery | 0.7467 |
| Control | 0.6501 |

**Observed Lift: 14.85%**

The free-delivery group recorded a higher number of night orders per assigned customer than the control group.

*Note: This is the observed lift; statistical significance has not been established by this result alone.*

## 📈 Project Visualizations

### 1. Day vs Night Contribution Margin
![Contribution Margin](visualizations/contribution_margin.png)

### 2. Day vs Night Average Order Value
![Average Order Value](visualizations/average_order_value.png)

### 3. Net GMV by City
![Net GMV by City](visualizations/net_gmv_by_city.png)

### 4. Day vs Night Refund Rate
![Refund Rate](visualizations/refund_rate.png)

### 5. Free-Delivery Experiment
![Free Delivery Experiment](visualizations/free_delivery_experiment.png)

## 💡 Key Business Insights

1. **Nighttime Profitability:** Night orders generate a negative contribution margin of ₹25.62 per order, compared with a positive daytime margin of ₹94.88.
2. **Average Order Value:** Night orders have a lower average order value than daytime orders.
3. **City Performance:** Hyderabad records the most negative nighttime contribution margin at ₹56.49 loss per order.
4. **Customer Retention:** Night customers demonstrate a strong repeat rate of 85.72%.
5. **Delivery Performance:** Nighttime on-time delivery is higher than daytime performance.
6. **Refund Performance:** Nighttime refund rates are higher than daytime rates.
7. **Experiment Results:** The free-delivery group shows an observed 14.85% lift in night orders per assigned customer.

## 📌 Conclusion

The analysis reveals that late-night food delivery operations are currently loss-making on a contribution-margin-per-order basis, despite strong repeat customer behavior and better on-time delivery performance.

The findings highlight opportunities to improve nighttime profitability through better pricing strategies, delivery cost optimization, refund reduction, and targeted promotional campaigns.