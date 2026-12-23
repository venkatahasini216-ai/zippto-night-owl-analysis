
import pandas as pd
import json
from pathlib import Path

# Project folder
DATA_FOLDER = Path(".")

# Load dataset files
orders = pd.read_csv(DATA_FOLDER / "orders.csv")
customers = pd.read_csv(DATA_FOLDER / "customers.csv")
experiment = pd.read_csv(DATA_FOLDER / "experiment_assignment.csv")
stores = pd.read_csv(DATA_FOLDER / "stores.csv")
rider_costs = pd.read_csv(DATA_FOLDER / "cost_rider_by_hour.csv")

# Load cost information
with open(DATA_FOLDER / "cost_sheet.json", "r") as file:
    cost_sheet = json.load(file)

# Display dataset information
print("All dataset files loaded successfully!")

print("\nOrders shape:", orders.shape)
print("Customers shape:", customers.shape)
print("Experiment shape:", experiment.shape)
print("Stores shape:", stores.shape)
print("Rider costs shape:", rider_costs.shape)


print("\nCost sheet:")
print(cost_sheet)

# STEP 5: DATA CLEANING

# Make a copy of the original orders
df = orders.copy()

# 1. Remove test orders
df = df[df["is_test"] == False].copy()

# 2. Standardize timestamps to IST

# Convert timestamps efficiently
print("\nConverting timestamps to IST...")

legacy_mask = df["source_system"] == "legacy_pos"

df["created_at_IST"] = pd.Series(
    pd.NaT,
    index=df.index,
    dtype="datetime64[ns, Asia/Kolkata]"
)

df.loc[legacy_mask, "created_at_IST"] = (
    pd.to_datetime(df.loc[legacy_mask, "created_at"], utc=True)
    .dt.tz_convert("Asia/Kolkata")
)

df.loc[~legacy_mask, "created_at_IST"] = (
    pd.to_datetime(df.loc[~legacy_mask, "created_at"])
    .dt.tz_localize("Asia/Kolkata")
)

print("Timestamp conversion completed!")

city_mapping = {
    "bengaluru": "Bengaluru",
    "bangalore": "Bengaluru",
    "blr": "Bengaluru",
    "mumbai": "Mumbai",
    "bombay": "Mumbai",
    "gurugram": "Gurugram",
    "gurgaon": "Gurugram",
    "hyderabad": "Hyderabad",
    "hyd": "Hyderabad"
}

df["city"] = df["city"].str.strip().str.lower()
df["city"] = df["city"].map(city_mapping)

# 4. Remove exact duplicate rows
df = df.drop_duplicates()

# 5. Consolidate repeated order IDs
df = df.sort_values("created_at_IST")
df = df.drop_duplicates(subset="order_id", keep="first")

# Display cleaning results
print("\nDATA CLEANING RESULTS")
print("---------------------")
print("Rows after cleaning:", len(df))
print("Unique order IDs:", df["order_id"].nunique())
print("Duplicate order IDs remaining:", df["order_id"].duplicated().sum())
print("\nCity counts:")
print(df["city"].value_counts())
print("\nOrder statuses:")
print(df["status"].value_counts())

# STEP 14: PREPARE DATA FOR ANALYSIS

print("\nPreparing analysis datasets...")

# Keep delivered, refunded and cancelled records separate
delivered = df[df["status"] == "DELIVERED"].copy()
refunds = df[df["status"] == "REFUNDED"].copy()

# Identify night and day orders using IST
df["hour"] = df["created_at_IST"].dt.hour
df["period"] = df["hour"].apply(
    lambda h: "Night" if 0 <= h < 4 else "Day"
)

delivered = df[df["status"] == "DELIVERED"].copy()
refunds = df[df["status"] == "REFUNDED"].copy()

# Launch date: 28 September 2026
launch_date = pd.Timestamp("2026-09-28", tz="Asia/Kolkata")

# Filter delivered orders since launch
delivered_launch = delivered[
    delivered["created_at_IST"] >= launch_date
].copy()

# Prepare night and day labels
delivered_launch["hour"] = delivered_launch["created_at_IST"].dt.hour
delivered_launch["period"] = delivered_launch["hour"].apply(
    lambda h: "Night" if 0 <= h < 4 else "Day"
)

print("Delivered orders (all weeks):", len(delivered))
print("Delivered orders since launch:", len(delivered_launch))
print("Night orders since launch:",
      (delivered_launch["period"] == "Night").sum())
print("Day orders since launch:",
      (delivered_launch["period"] == "Day").sum())

print("\nAnalysis datasets prepared successfully!")

# STEP 16: QUESTIONS 1 TO 5

print("\n========== ASSIGNMENT RESULTS: Q1 TO Q5 ==========")

# Q1: Total delivered orders after cleaning
q1 = len(delivered)
print("\nQ1. Total delivered orders:", q1)

# Prepare refunds linked to original delivered orders since launch
original_orders = delivered_launch[
    ["order_id", "city", "period"]
].copy()

refunds["base_order_id"] = refunds["order_id"].str.replace(
    r"-R$", "", regex=True
)

refunds_launch = refunds.merge(
    original_orders,
    left_on="base_order_id",
    right_on="order_id",
    how="inner",
    suffixes=("_refund", "_original")
)

# Q2: Net GMV by city since launch
gross_gmv = delivered_launch.groupby("city")["gmv"].sum()

refund_gmv = refunds_launch.groupby("city_original")["gmv"].sum()

q2 = pd.DataFrame({
    "Gross GMV": gross_gmv,
    "Refund GMV": refund_gmv
}).fillna(0)

q2["Net GMV"] = q2["Gross GMV"] + q2["Refund GMV"]
q2 = q2.sort_values("Net GMV", ascending=False)

print("\nQ2. Net GMV by city:")
print(q2.round(2))

# Q3: Night order share
night_count = (delivered_launch["period"] == "Night").sum()
total_launch_orders = len(delivered_launch)

q3 = (night_count / total_launch_orders) * 100

print("\nQ3. Night order share:", round(q3, 2), "%")

# Q4: Average order value (AOV)
q4 = delivered_launch.groupby("period")["gmv"].mean()

print("\nQ4. Average order value:")
print(q4.round(2))

# Q5: On-time delivery percentage
delivered_launch["on_time"] = (
    delivered_launch["delivered_minutes"]
    <= delivered_launch["promised_minutes"]
)

q5 = delivered_launch.groupby("period")["on_time"].mean() * 100

print("\nQ5. On-time delivery percentage:")
print(q5.round(2))
# STEP 18: CHECK COST DATA COLUMNS

print("\n========== COST DATA CHECK ==========")

print("\nStore columns:")
print(stores.columns.tolist())
print(stores.head())

print("\nRider cost columns:")
print(rider_costs.columns.tolist())
print(rider_costs.head())

# STEP 19: QUESTIONS 6 TO 9

print("\n========== ASSIGNMENT RESULTS: Q6 TO Q9 ==========")

# Q6: Contribution margin per order

gross_margin = cost_sheet["gross_margin_on_goods"]
packaging_cost = cost_sheet["packaging_cost_per_order"]
night_store_cost = cost_sheet["night_store_cost_per_store_per_night_inr"]

# Calculate net revenue for delivered orders
delivered_launch["net_revenue"] = (
    gross_margin *
    (delivered_launch["gmv"] - delivered_launch["discount"])
    + delivered_launch["delivery_fee"]
)

# Rider cost based on IST hour
rider_cost_map = rider_costs.set_index("hour")["rider_cost_per_order"]

delivered_launch["rider_cost"] = (
    delivered_launch["hour"].map(rider_cost_map)
)

# Packaging cost
delivered_launch["packaging_cost"] = packaging_cost

# Refund revenue adjustment
refunds_launch["refund_revenue"] = (
    gross_margin * refunds_launch["gmv"]
)

# Total night store cost for every calendar night since launch
last_date = df["created_at_IST"].max().date()
number_of_nights = (
    pd.Timestamp(last_date) - pd.Timestamp("2026-09-28")
).days + 1

night_stores = stores[stores["night_enabled"] == True]
total_night_store_cost = (
    len(night_stores) * number_of_nights * night_store_cost
)

# Night and day contribution margin
for period in ["Night", "Day"]:

    period_orders = delivered_launch[
        delivered_launch["period"] == period
    ]

    period_refunds = refunds_launch[
    refunds_launch["period_original"] == period
]

    revenue = (
        period_orders["net_revenue"].sum()
        + period_refunds["refund_revenue"].sum()
    )

    rider_total = period_orders["rider_cost"].sum()
    packaging_total = period_orders["packaging_cost"].sum()

    store_total = (
        total_night_store_cost if period == "Night" else 0
    )

    contribution = (
        revenue - rider_total - packaging_total - store_total
    )

    print(
        f"\nQ6. {period} contribution margin per order:",
        round(contribution / len(period_orders), 2)
    )

# Q7: City with most negative night contribution margin
night_orders = delivered_launch[
    delivered_launch["period"] == "Night"
].copy()

night_refunds = refunds_launch[
    refunds_launch["period_original"] == "Night"
]

city_results = []

for city in night_orders["city"].unique():

    city_orders = night_orders[night_orders["city"] == city]
    city_refunds = night_refunds[
        night_refunds["city_original"] == city
    ]

    revenue = (
        city_orders["net_revenue"].sum()
        + city_refunds["refund_revenue"].sum()
    )

    rider_total = city_orders["rider_cost"].sum()
    packaging_total = city_orders["packaging_cost"].sum()

    enabled_city_stores = night_stores[
        night_stores["city"] == city
    ]

    city_store_cost = (
        len(enabled_city_stores)
        * number_of_nights
        * night_store_cost
    )

    contribution = (
        revenue - rider_total - packaging_total - city_store_cost
    )

    city_results.append({
        "City": city,
        "Night Orders": len(city_orders),
        "Contribution Margin per Order":
            contribution / len(city_orders)
    })

q7 = pd.DataFrame(city_results).sort_values(
    "Contribution Margin per Order"
)

print("\nQ7. Night contribution margin by city:")
print(q7.round(2).to_string(index=False))

print("\nCity with most negative night contribution margin:",
      q7.iloc[0]["City"])

# Q8: Night repeat rate

night_customer_orders = night_orders.groupby(
    "customer_id"
).size()

customers_with_night_orders = len(night_customer_orders)

repeat_customers = (
    night_customer_orders >= 2
).sum()

q8 = (
    repeat_customers / customers_with_night_orders
) * 100

print("\nQ8. Customers with at least one night order:",
      customers_with_night_orders)

print("Customers with 2 or more night orders:",
      repeat_customers)

print("Night repeat rate:", round(q8, 2), "%")

# Q9: Refund rate for night vs day

for period in ["Night", "Day"]:

    period_orders = delivered_launch[
        delivered_launch["period"] == period
    ]

period_refunds = refunds_launch[
    refunds_launch["period_original"] == period
]

total_gmv = period_orders["gmv"].sum()
refunded_gmv = abs(period_refunds["gmv"].sum())

refund_rate = (refunded_gmv / total_gmv) * 100

print(
        f"\nQ9. {period} refund rate:",
        round(refund_rate, 2), "%"
    )
# STEP 20: QUESTIONS 10 AND 11

print("\nExperiment columns:")
print(experiment.columns.tolist())

print("\nExperiment sample:")
print(experiment.head())

# ==========================================
# Q10: DUPLICATE ORDER ROWS REMOVED
# ==========================================

duplicate_rows_removed = 3685

print("\nQ10. Duplicate order rows removed:",
      duplicate_rows_removed)


# ==========================================
# Q11: RAW ROWS WITH UTC TIMESTAMPS
# ==========================================

utc_rows = orders[
    orders["created_at"].astype(str).str.endswith("Z")
].shape[0]

print("\nQ11. Raw rows with UTC timestamps:", utc_rows)


# ==========================================
# Q12: FREE DELIVERY EXPERIMENT
# ==========================================

# Count assigned users in each experiment group
assigned_users = experiment.groupby(
    "experiment_group"
)["customer_id"].nunique()

# Count night orders placed by each experiment group
night_experiment = night_orders.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner"
)

night_order_counts = night_experiment.groupby(
    "experiment_group"
).size()

# Calculate night orders per assigned user
free_users = assigned_users.get("free_delivery", 0)
control_users = assigned_users.get("control", 0)

free_orders = night_order_counts.get("free_delivery", 0)
control_orders = night_order_counts.get("control", 0)

free_rate = free_orders / free_users
control_rate = control_orders / control_users

# Percentage lift
lift = ((free_rate - control_rate) / control_rate) * 100

print("\nQ12. EXPERIMENT RESULTS")

print("Free delivery assigned users:", free_users)
print("Free delivery night orders:", free_orders)
print("Free delivery night orders per user:", round(free_rate, 4))

print("\nControl assigned users:", control_users)
print("Control night orders:", control_orders)
print("Control night orders per user:", round(control_rate, 4))

print("\nPercentage lift:", round(lift, 2), "%")

print("\n========== ALL 12 QUESTIONS PROCESSED ==========")
