import pandas as pd

orders = pd.read_csv("orders.csv")

# Convert legacy_pos timestamps from UTC to IST
legacy_mask = orders["source_system"] == "legacy_pos"

orders.loc[legacy_mask, "created_at_IST"] = (
    pd.to_datetime(
        orders.loc[legacy_mask, "created_at"],
        utc=True
    )
    .dt.tz_convert("Asia/Kolkata")
)

# App timestamps are already in IST
app_mask = orders["source_system"] == "app"

orders.loc[app_mask, "created_at_IST"] = (
    pd.to_datetime(
        orders.loc[app_mask, "created_at"],
        errors="coerce"
    )
    .dt.tz_localize("Asia/Kolkata")
)

# Compare matching orders
app = orders[app_mask][["order_id", "created_at_IST"]]
legacy = orders[legacy_mask][["order_id", "created_at_IST"]]

matched = app.merge(
    legacy,
    on="order_id",
    suffixes=("_app", "_legacy")
)

print("\n--- STANDARDIZED TIMESTAMP CHECK ---")
print("Matching orders:", len(matched))

print(
    "Matching timestamps:",
    (
        matched["created_at_IST_app"]
        == matched["created_at_IST_legacy"]
    ).sum()
)

print("\n--- SOURCE-WISE TIMESTAMP CHECK ---")
print(orders.groupby("source_system")["created_at_IST"].agg(
    ["count", "min", "max"]
))