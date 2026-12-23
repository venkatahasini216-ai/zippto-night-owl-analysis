import pandas as pd

df = pd.read_csv("analysis_orders_IST_exact_dedup.csv")

# Remove extra spaces and standardize capitalization
df["city"] = df["city"].str.strip().str.lower()

# Standardize city names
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

df["city"] = df["city"].map(city_mapping)

if df["city"].isna().any():
    print("Unrecognized city names found. Stopping.")
    print(df[df["city"].isna()])
    raise SystemExit

# Verify repeated records match except source_system
repeated = df[df.duplicated("order_id", keep=False)]

check_columns = [
    col for col in df.columns
    if col not in ["order_id", "source_system", "created_at"]
]

conflicts = repeated.groupby("order_id")[check_columns].nunique(
    dropna=False
)

bad_ids = conflicts[(conflicts > 1).any(axis=1)]

if len(bad_ids) > 0:
    print("Unexpected differences found. Stopping.")
    print(bad_ids.head(10).to_string())
    raise SystemExit

# Consolidate to one row per order
aggregations = {
    col: "first"
    for col in df.columns
    if col not in ["order_id", "source_system"]
}

aggregations["source_system"] = lambda x: " + ".join(
    sorted(set(x))
)

final_df = df.groupby("order_id", as_index=False).agg(aggregations)

final_df.to_csv("analysis_orders_IST_consolidated.csv", index=False)

print("\n--- CONSOLIDATION RESULTS ---")
print("Rows before:", len(df))
print("Rows after:", len(final_df))
print("Orders consolidated:", len(df) - len(final_df))
print("Remaining duplicate IDs:", final_df["order_id"].duplicated().sum())

print("\n--- CITY DISTRIBUTION ---")
print(final_df["city"].value_counts().to_string())

print("\nSaved: analysis_orders_IST_consolidated.csv")