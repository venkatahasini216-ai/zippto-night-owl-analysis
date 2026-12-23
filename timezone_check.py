
import pandas as pd

orders = pd.read_csv("orders.csv")

print("\n--- Timestamp Examples by Source ---")

for source in orders["source_system"].unique():
    print(f"\nSource: {source}")

    sample = orders[
        orders["source_system"] == source
    ]["created_at"].head(10)

    print(sample.to_string(index=False))

print("\n--- Timestamp Format Distribution ---")

timestamps = orders["created_at"].astype(str)

print("Contains Z:", timestamps.str.endswith("Z").sum())

print(
    "Contains timezone offset:",
    timestamps.str.contains(r"[+-]\d{2}:?\d{2}$").sum()
)

print(
    "No visible timezone:",
    (
        ~timestamps.str.contains(
            r"(Z|[+-]\d{2}:?\d{2})$"
        )
    ).sum()
)
