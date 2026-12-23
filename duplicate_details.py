import pandas as pd

df = pd.read_csv("analysis_orders_IST.csv")

# Check exact duplicate rows
print("\n--- EXACT DUPLICATE ROWS ---")
print("Exact duplicate rows:", df.duplicated().sum())

# Check repeated IDs within the same source
print("\n--- REPEATED IDs WITHIN EACH SOURCE ---")

source_groups = (
    df.groupby(["order_id", "source_system"])
    .size()
    .reset_index(name="count")
)

repeated_source = source_groups[source_groups["count"] > 1]

print("Repeated ID-source combinations:", len(repeated_source))
print("Extra rows within sources:", (repeated_source["count"] - 1).sum())

# Check whether repeated order IDs have conflicting business data
business_columns = [
    "customer_id", "store_id", "rider_id", "city",
    "created_at_IST", "status", "gmv", "discount",
    "delivery_fee", "promo_code", "promised_minutes",
    "delivered_minutes"
]

duplicate_ids = df[df.duplicated("order_id", keep=False)]

conflicts = (
    duplicate_ids.groupby("order_id")[business_columns]
    .nunique(dropna=False)
)

conflicting_ids = conflicts[(conflicts > 1).any(axis=1)]

print("\n--- CONFLICT CHECK ---")
print("Repeated IDs with conflicting business data:", len(conflicting_ids))

print("\n--- SAMPLE CONFLICTING RECORDS ---")

if len(conflicting_ids) > 0:
    sample_ids = conflicting_ids.head(5).index

    print(
        duplicate_ids[duplicate_ids["order_id"].isin(sample_ids)][
            ["order_id", "source_system"] + business_columns
        ].to_string(index=False)
    )
else:
    print("No conflicting records found.")