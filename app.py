
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import json
from pathlib import Path

# ---------------------------------
# PAGE SETTINGS
# ---------------------------------
st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.subheader("Late-Night Order Business Performance Dashboard")
st.caption("Business analysis | Bengaluru, Mumbai, Hyderabad and Gurugram")

# ---------------------------------
# LOAD DATA
# ---------------------------------
@st.cache_data
def load_data():
    orders = pd.read_csv("analysis_orders_IST_consolidated.csv")
    stores = pd.read_csv("stores.csv")
    rider_costs = pd.read_csv("cost_rider_by_hour.csv")

    with open("cost_sheet.json", "r") as file:
        costs = json.load(file)

    experiment = pd.read_csv("experiment_assignment.csv")

    return orders, stores, rider_costs, costs, experiment


try:
    df, stores, rider_costs, costs, experiment = load_data()
except Exception as e:
    st.error(f"Could not load project data: {e}")
    st.stop()

# ---------------------------------
# PREPARE DATA
# ---------------------------------
df["created_at_IST"] = pd.to_datetime(
    df["created_at_IST"], errors="coerce"
)

df["hour_IST"] = pd.to_numeric(df["hour_IST"], errors="coerce")
df["created_date"] = df["created_at_IST"].dt.date

launch_date = pd.Timestamp("2026-09-28").date()

df = df[
    (df["created_date"] >= launch_date) &
    (df["is_test"] == False)
].copy()

df["period"] = df["hour_IST"].apply(
    lambda hour: "Night" if 0 <= hour < 4 else "Day"
)

delivered = df[df["status"] == "DELIVERED"].copy()
refunds = df[df["status"] == "REFUNDED"].copy()

# ---------------------------------
# COST CALCULATIONS
# ---------------------------------
gross_margin = costs["gross_margin_on_goods"]
packaging_cost = costs["packaging_cost_per_order"]
night_store_cost = costs["night_store_cost_per_store_per_night_inr"]

delivered["net_revenue"] = (
    gross_margin * (delivered["gmv"] - delivered["discount"])
    + delivered["delivery_fee"]
)

rider_map = rider_costs.set_index("hour")["rider_cost_per_order"]
delivered["rider_cost"] = delivered["hour_IST"].map(rider_map)
delivered["packaging_cost"] = packaging_cost

# Link refunds to their original delivered orders
refunds["base_order_id"] = refunds["order_id"].astype(str).str.replace(
    r"-R$", "", regex=True
)

original_orders = delivered[
    ["order_id", "city", "period", "gmv"]
].copy()

refunds_linked = refunds.merge(
    original_orders,
    left_on="base_order_id",
    right_on="order_id",
    how="inner",
    suffixes=("_refund", "_original")
)

refunds_linked["refund_revenue"] = (
    gross_margin * refunds_linked["gmv_refund"]
)

# Number of nights since launch
last_date = df["created_date"].max()
number_of_nights = (last_date - launch_date).days + 1

stores["night_enabled"] = (
    stores["night_enabled"].astype(str).str.lower()
    .isin(["true", "1", "yes"])
)

night_stores = stores[stores["night_enabled"]]

total_night_store_cost = (
    len(night_stores) * number_of_nights * night_store_cost
)

# ---------------------------------
# PERIOD PERFORMANCE
# ---------------------------------
period_results = []

for period in ["Day", "Night"]:
    period_orders = delivered[delivered["period"] == period]

    period_refunds = refunds_linked[
        refunds_linked["period_original"] == period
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

    order_count = len(period_orders)

    period_results.append({
        "Period": period,
        "Orders": order_count,
        "Contribution Margin": contribution,
        "Margin per Order": (
            contribution / order_count if order_count else 0
        ),
        "AOV": (
            period_orders["gmv"].mean() if order_count else 0
        )
    })

period_df = pd.DataFrame(period_results)

# ---------------------------------
# REFUND RATES
# ---------------------------------
refund_summary = []

for period in ["Day", "Night"]:
    original = delivered[delivered["period"] == period]
    refunded = refunds_linked[
        refunds_linked["period_original"] == period
    ]

    original_gmv = original["gmv"].sum()
    refund_gmv = refunded["gmv_refund"].abs().sum()
    rate = (
        refund_gmv / original_gmv * 100
        if original_gmv else 0
    )

    refund_summary.append({
        "Period": period,
        "Refund Rate (%)": rate
    })

refund_df = pd.DataFrame(refund_summary)

# ---------------------------------
# CITY-WISE NIGHT CONTRIBUTION
# ---------------------------------
city_results = []

for city in delivered["city"].dropna().unique():
    city_orders = delivered[
        (delivered["city"] == city) &
        (delivered["period"] == "Night")
    ]

    city_refunds = refunds_linked[
        (refunds_linked["city_original"] == city) &
        (refunds_linked["period_original"] == "Night")
    ]

    city_stores = night_stores[night_stores["city"] == city]

    revenue = (
        city_orders["net_revenue"].sum()
        + city_refunds["refund_revenue"].sum()
    )

    rider_total = city_orders["rider_cost"].sum()
    packaging_total = city_orders["packaging_cost"].sum()

    store_total = (
        len(city_stores) * number_of_nights * night_store_cost
    )

    contribution = (
        revenue - rider_total - packaging_total - store_total
    )

    count = len(city_orders)

    city_results.append({
        "City": city,
        "Night Orders": count,
        "Contribution Margin": contribution,
        "Margin per Order": contribution / count if count else 0
    })

city_df = pd.DataFrame(city_results).sort_values(
    "Margin per Order"
)

# ---------------------------------
# DASHBOARD DISPLAY
# ---------------------------------
total_orders = len(delivered)
night_orders = len(delivered[delivered["period"] == "Night"])
night_share = night_orders / total_orders * 100 if total_orders else 0

night_margin = period_df.loc[
    period_df["Period"] == "Night", "Margin per Order"
].iloc[0]

day_margin = period_df.loc[
    period_df["Period"] == "Day", "Margin per Order"
].iloc[0]

st.divider()
st.header("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Delivered Orders", f"{total_orders:,}")
col2.metric("Night Orders", f"{night_orders:,}")
col3.metric("Night Order Share", f"{night_share:.2f}%")
col4.metric("Night Margin / Order", f"₹{night_margin:.2f}")

st.divider()
st.header("☀️ Day vs 🌙 Night Performance")

st.dataframe(
    period_df.style.format({
        "Contribution Margin": "₹{:,.2f}",
        "Margin per Order": "₹{:,.2f}",
        "AOV": "₹{:,.2f}"
    }),
    use_container_width=True
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Contribution Margin per Order")
    margin_chart = period_df.set_index("Period")[
        ["Margin per Order"]
    ]
    st.bar_chart(margin_chart)

with col2:
    st.subheader("Delivered Orders by Period")
    order_chart = period_df.set_index("Period")[["Orders"]]
    st.bar_chart(order_chart)

st.divider()
st.header("🏙️ City-wise Night Performance")

st.dataframe(
    city_df.style.format({
        "Contribution Margin": "₹{:,.2f}",
        "Margin per Order": "₹{:,.2f}"
    }),
    use_container_width=True
)

st.subheader("Night Contribution Margin per Order by City")
st.bar_chart(
    city_df.set_index("City")[["Margin per Order"]]
)

st.divider()
st.header("↩️ Refund Analysis")

st.dataframe(
    refund_df.style.format({
        "Refund Rate (%)": "{:.2f}%"
    }),
    use_container_width=True
)

st.bar_chart(
    refund_df.set_index("Period")[["Refund Rate (%)"]]
)

st.divider()
st.header("🧪 Free-Delivery Experiment")

night_experiment_orders = delivered[
    (delivered["period"] == "Night")
].merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner"
)

assigned_customers = experiment.groupby(
    "experiment_group"
)["customer_id"].nunique()

night_orders_by_group = night_experiment_orders.groupby(
    "experiment_group"
)["order_id"].count()

experiment_results = pd.DataFrame({
    "Assigned Customers": assigned_customers,
    "Night Orders": night_orders_by_group
}).fillna(0)

experiment_results["Orders per Customer"] = (
    experiment_results["Night Orders"] /
    experiment_results["Assigned Customers"]
)

st.dataframe(
    experiment_results.style.format({
        "Orders per Customer": "{:.4f}"
    }),
    use_container_width=True
)

if (
    "free_delivery" in experiment_results.index
    and "control" in experiment_results.index
):
    control_rate = experiment_results.loc[
        "control", "Orders per Customer"
    ]
    free_rate = experiment_results.loc[
        "free_delivery", "Orders per Customer"
    ]

    lift = (
        (free_rate - control_rate) / control_rate * 100
        if control_rate else 0
    )

    st.metric("Observed Free-Delivery Lift", f"{lift:.2f}%")

st.caption(
    "Note: Observed experiment lift is descriptive and does not "
    "establish statistical significance."
)

st.divider()
st.header("💡 Business Insights")

st.write(
    f"- Night orders account for **{night_share:.2f}%** "
    "of delivered orders."
)

st.write(
    f"- Night contribution margin per order is **₹{night_margin:.2f}**, "
    f"compared with **₹{day_margin:.2f}** during the day."
)

if not city_df.empty:
    worst_city = city_df.iloc[0]
    st.write(
        f"- **{worst_city['City']}** has the lowest night "
        f"contribution margin per order (₹{worst_city['Margin per Order']:.2f})."
    )

st.write("- Review late-night operating costs and rider allocation.")
st.write("- Improve night-order quality and monitor refund rates.")
st.write("- Evaluate free-delivery promotions alongside profitability.")

st.divider()
st.caption("Zippto Night Owl | Business Analytics Project | 2026")
