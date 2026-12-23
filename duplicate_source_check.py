import pandas as pd

df = pd.read_csv("analysis_orders_IST_exact_dedup.csv")

repeated = df[df.duplicated("order_id", keep=False)]

source_patterns = (
    repeated.groupby("order_id")["source_system"]
    .agg(lambda x: " + ".join(sorted(x)))
)

print("\n--- SOURCE PATTERNS ---")
print(source_patterns.value_counts().to_string())

print("\n--- ROW COUNT PER REPEATED ORDER ID ---")
print(repeated.groupby("order_id").size().value_counts().to_string())

print("\n--- SAMPLE SAME-SOURCE DUPLICATES ---")
same_source_ids = source_patterns[
    ~source_patterns.str.contains(r"\+")
].head(5).index

print(
    repeated[repeated["order_id"].isin(same_source_ids)][
        ["order_id", "source_system", "city", "gmv", "status"]
    ].to_string(index=False)
)