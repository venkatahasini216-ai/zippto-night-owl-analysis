import pandas as pd

df = pd.read_csv("analysis_orders_IST.csv")

before = len(df)

# Remove only rows that are identical in every column
df_clean = df.drop_duplicates().copy()

after = len(df_clean)

df_clean.to_csv(
    "analysis_orders_IST_exact_dedup.csv",
    index=False
)

print("\n--- EXACT DUPLICATE CLEANING ---")
print("Rows before:", before)
print("Rows after:", after)
print("Rows removed:", before - after)
print("Repeated order IDs still remaining:",
      df_clean["order_id"].duplicated().sum())

print("\nSaved: analysis_orders_IST_exact_dedup.csv")