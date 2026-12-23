import pandas as pd

# Load orders
orders = pd.read_csv("orders.csv")

# Create a timezone-aware IST timestamp column
orders["created_at_IST"] = pd.Series(
    pd.NaT,
    index=orders.index,
    dtype="datetime64[ns, Asia/Kolkata]"
)

# Convert legacy POS timestamps from UTC to IST
legacy = orders["source_system"] == "legacy_pos"

orders.loc[legacy, "created_at_IST"] = (
    pd.to_datetime(
        orders.loc[legacy, "created_at"],
        utc=True
    ).dt.tz_convert("Asia/Kolkata")
)

# App timestamps are already in IST
app = orders["source_system"] == "app"

orders.loc[app, "created_at_IST"] = (
    pd.to_datetime(
        orders.loc[app, "created_at"],
        errors="coerce"
    ).dt.tz_localize("Asia/Kolkata")
)

# Extract IST hour
orders["hour_IST"] = orders["created_at_IST"].dt.hour

# Remove test orders for the analysis dataset
analysis = orders[orders["is_test"] == False].copy()

# Save both datasets
orders.to_csv("prepared_orders_IST.csv", index=False)
analysis.to_csv("analysis_orders_IST.csv", index=False)

print("\n--- IST DATASET CREATED ---")
print("All orders:", len(orders))
print("Non-test orders:", len(analysis))
print("Test orders remaining:", analysis["is_test"].sum())
print("Missing IST timestamps:", orders["created_at_IST"].isna().sum())
print("Repeated order IDs:", analysis["order_id"].duplicated().sum())

print("\n--- ORDERS BY IST HOUR ---")
print(analysis.groupby("hour_IST").size().to_string())

print("\nSaved: prepared_orders_IST.csv")
print("Saved: analysis_orders_IST.csv")