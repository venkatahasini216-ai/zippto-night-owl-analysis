import pandas as pd

df = pd.read_csv("analysis_orders_IST_exact_dedup.csv")

duplicate_ids = df[df.duplicated("order_id", keep=False)]

columns = [
    "customer_id", "store_id", "rider_id", "city",
    "created_at_IST", "status", "gmv", "discount",
    "delivery_fee", "promo_code", "promised_minutes",
    "delivered_minutes"
]

conflicts = duplicate_ids.groupby("order_id")[columns].nunique(
    dropna=False
)

print("\n--- CONFLICTING COLUMNS ---")
print((conflicts > 1).sum().sort_values(ascending=False).to_string())

print("\n--- REPEATED ORDER ID SUMMARY ---")
print("Repeated IDs:", duplicate_ids["order_id"].nunique())
print("Rows involved:", len(duplicate_ids))