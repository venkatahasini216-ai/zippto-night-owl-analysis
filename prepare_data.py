
import pandas as pd

# Load datasets
orders = pd.read_csv("orders.csv")
stores = pd.read_csv("stores.csv")
costs = pd.read_csv("cost_rider_by_hour.csv")
experiment = pd.read_csv("experiment_assignment.csv")

# Standardize city names
orders["city"] = orders["city"].str.strip().str.title()
stores["city"] = stores["city"].str.strip().str.title()

# Convert order timestamps
orders["created_at"] = pd.to_datetime(
    orders["created_at"],
    format="mixed",
    utc=True
)

# Extract order hour
orders["hour"] = orders["created_at"].dt.hour

# Merge store information
analysis = orders.merge(
    stores[["store_id", "night_enabled"]],
    on="store_id",
    how="left"
)

# Merge hourly rider costs
analysis = analysis.merge(
    costs,
    on="hour",
    how="left"
)

# Merge experiment assignment
analysis = analysis.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="left"
)

# Display results
print("\n--- Prepared Dataset ---")
print("Rows:", analysis.shape[0])
print("Columns:", analysis.shape[1])

print("\n--- New Columns ---")
print(analysis[[
    "order_id",
    "hour",
    "night_enabled",
    "rider_cost_per_order",
    "experiment_group"
]].head(10))

# Save prepared dataset
analysis.to_csv("prepared_orders.csv", index=False)

print("\nPrepared dataset saved successfully!")
# Validate prepared dataset

print("\n--- Data Validation ---")

print("Total rows:", len(analysis))
print("Unique order IDs:", analysis["order_id"].nunique())

print("\n--- Missing Values in New Columns ---")
print(
    analysis[
        [
            "night_enabled",
            "rider_cost_per_order",
            "experiment_group"
        ]
    ].isnull().sum()
)

print("\n--- Duplicate Order IDs ---")
print(analysis["order_id"].duplicated().sum())

print("\n--- Night-Enabled Distribution ---")
print(analysis["night_enabled"].value_counts())

print("\n--- Experiment Group Distribution ---")
print(analysis["experiment_group"].value_counts())
# Investigate missing experiment assignments

missing_experiment = analysis[
    analysis["experiment_group"].isnull()
]

print("\n--- Missing Experiment Investigation ---")

print("Missing experiment records:", len(missing_experiment))

print("\nTest order distribution:")
print(missing_experiment["is_test"].value_counts())

print("\nStatus distribution:")
print(missing_experiment["status"].value_counts())

print("\nAll test orders:")
print(analysis["is_test"].value_counts())
# Create analysis dataset without test orders
analysis_clean = analysis[analysis["is_test"] == False].copy()

print("\n--- Analysis Dataset ---")
print("Original rows:", len(analysis))
print("Rows after excluding test orders:", len(analysis_clean))
print("Test orders remaining:", analysis_clean["is_test"].sum())

print("\n--- Order Status ---")
print(analysis_clean["status"].value_counts())

# Save analysis dataset
analysis_clean.to_csv("analysis_orders.csv", index=False)

print("\nAnalysis dataset saved successfully!")
# Analyze orders by hour
print("\n--- Orders by Hour ---")

hourly_orders = (
    analysis_clean.groupby("hour")
    .size()
    .reset_index(name="total_orders")
)

print(hourly_orders.to_string(index=False))

# Save hourly order summary
hourly_orders.to_csv("hourly_orders.csv", index=False)

print("\nHourly order summary saved successfully!")
# Analyze orders by hour
print("\n--- Orders by Hour ---")

hourly_orders = (
    analysis_clean.groupby("hour")
    .size()
    .reset_index(name="total_orders")
)

print(hourly_orders.to_string(index=False))

hourly_orders.to_csv("hourly_orders.csv", index=False)

print("\nHourly order summary saved successfully!")
print("\n========== ORDERS BY HOUR ==========")

hourly_orders = analysis_clean.groupby("hour").size()

print(hourly_orders)

hourly_orders.to_csv("hourly_orders.csv")

print("\n========== ANALYSIS COMPLETED ==========")
print("TEST: NEW CODE IS RUNNING")