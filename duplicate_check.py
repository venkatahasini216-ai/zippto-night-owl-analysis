import pandas as pd

df = pd.read_csv("analysis_orders_IST.csv")

# Find repeated order IDs
duplicates = df[df.duplicated("order_id", keep=False)].copy()

print("\n--- DUPLICATE SUMMARY ---")
print("Rows involved:", len(duplicates))
print("Repeated order IDs:", duplicates["order_id"].nunique())

print("\n--- SOURCE SYSTEM DISTRIBUTION ---")
print(duplicates["source_system"].value_counts())

print("\n--- DUPLICATE SOURCE PATTERNS ---")
source_counts = duplicates.groupby("order_id")["source_system"].nunique()

print("Orders appearing in both systems:", (source_counts == 2).sum())
print("Orders repeated within one system:", (source_counts == 1).sum())

print("\n--- STATUS DISTRIBUTION ---")
print(duplicates["status"].value_counts())

print("\n--- SAMPLE REPEATED ORDERS ---")
sample_ids = duplicates["order_id"].drop_duplicates().head(5)

print(
    duplicates[duplicates["order_id"].isin(sample_ids)][
        ["order_id", "source_system", "created_at_IST",
         "status", "gmv", "discount", "delivery_fee"]
    ].to_string(index=False)
)