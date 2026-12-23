import pandas as pd

orders = pd.read_csv("orders.csv")

app = orders[orders["source_system"] == "app"].copy()
legacy = orders[orders["source_system"] == "legacy_pos"].copy()

app["app_time"] = pd.to_datetime(
    app["created_at"], errors="coerce"
)

legacy["legacy_time"] = pd.to_datetime(
    legacy["created_at"], utc=True, errors="coerce"
).dt.tz_localize(None)

matched = app[["order_id", "app_time"]].merge(
    legacy[["order_id", "legacy_time"]],
    on="order_id"
)

matched["difference_minutes"] = (
    matched["app_time"] - matched["legacy_time"]
).dt.total_seconds() / 60

print("\n--- MATCHED ORDER TIMESTAMP COMPARISON ---")
print("Matching orders:", len(matched))

print("\n--- TIME DIFFERENCE DISTRIBUTION ---")
print(matched["difference_minutes"].value_counts().head(15))

print("\nExactly 5 hours 30 minutes difference:")
print((matched["difference_minutes"] == 330).sum())

print("\nOther matching examples:")
print(matched.head(10).to_string(index=False))