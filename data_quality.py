
import pandas as pd

# Load orders dataset
orders = pd.read_csv("orders.csv")

# Check dataset information
print("\n--- Dataset Information ---")
print(orders.info())

# Check missing values
print("\n--- Missing Values ---")
print(orders.isnull().sum())

# Check duplicate records
print("\n--- Duplicate Records ---")
print(orders.duplicated().sum())

# Check order status
print("\n--- Order Status ---")
print(orders["status"].value_counts())

# Check test orders
print("\n--- Test Orders ---")
print(orders["is_test"].value_counts())

# Check order date range
orders["created_at"] = pd.to_datetime(
    orders["created_at"],
    format="mixed",
    errors="coerce",
    utc=True
)

print("\n--- Order Date Range ---")
print("First order:", orders["created_at"].min())
print("Last order:", orders["created_at"].max())
# Check duplicate order IDs
print("\n--- Duplicate Order IDs ---")
print(orders["order_id"].duplicated().sum())

# Display sample duplicate orders
print("\n--- Sample Duplicate Orders ---")
duplicates = orders[orders["order_id"].duplicated(keep=False)]

print(duplicates.head(10))
# Count how many times each order ID appears
order_counts = orders["order_id"].value_counts()

# Find order IDs appearing more than once
repeated_orders = order_counts[order_counts > 1]

print("\n--- Repeated Order ID Summary ---")
print("Number of repeated order IDs:", len(repeated_orders))

print("\n--- Frequency of Repeated Orders ---")
print(repeated_orders.value_counts().sort_index())

# Display one order that appears more than once
sample_id = repeated_orders.index[0]

print("\n--- Example of a Repeated Order ---")
print(orders[orders["order_id"] == sample_id].to_string(index=False))
# Check source system distribution
print("\n--- Source System Distribution ---")
print(orders["source_system"].value_counts())

# Check repeated order IDs by source system
print("\n--- Source Systems of Repeated Orders ---")
print(
    orders[orders["order_id"].duplicated(keep=False)]
    ["source_system"]
    .value_counts()
)
# Check repeated order IDs with different timestamps
duplicate_orders = orders[
    orders["order_id"].duplicated(keep=False)
].copy()

duplicate_orders["created_at"] = pd.to_datetime(
    duplicate_orders["created_at"],
    format="mixed",
    utc=True
)

timestamp_check = duplicate_orders.groupby("order_id")[
    "created_at"
].nunique()

print("\n--- Duplicate Timestamp Analysis ---")
print("Repeated IDs:", len(timestamp_check))
print(
    "IDs with different timestamps:",
    (timestamp_check > 1).sum()
)
print(
    "IDs with same timestamp:",
    (timestamp_check == 1).sum()
)
# Load supporting datasets
costs = pd.read_csv("cost_rider_by_hour.csv")
stores = pd.read_csv("stores.csv")
customers = pd.read_csv("customers.csv")
experiment = pd.read_csv("experiment_assignment.csv")
riders = pd.read_csv("riders.csv")

# Check hourly rider costs
print("\n--- Rider Cost by Hour ---")
print(costs.to_string(index=False))

# Check store information
print("\n--- Store Information ---")
print(stores.head(10).to_string(index=False))

# Check experiment groups
print("\n--- Experiment Group Distribution ---")
print(experiment["experiment_group"].value_counts())

# Check customer cities
print("\n--- Customer City Distribution ---")
print(customers["city"].value_counts())

# Check rider cities
print("\n--- Rider City Distribution ---")
print(riders["city"].value_counts())
# Analyze night-enabled stores
print("\n--- Night-Enabled Store Analysis ---")

print("\nStores by city:")
print(stores.groupby("city")["store_id"].count())

print("\nNight-enabled stores by city:")
print(
    stores.groupby(["city", "night_enabled"])
    ["store_id"]
    .count()
)

print("\nOverall night-enabled store count:")
print(stores["night_enabled"].value_counts())
# Analyze hourly rider costs
print("\n--- Hourly Rider Cost Analysis ---")

print(costs.to_string(index=False))

print("\n--- Rider Cost Statistics ---")
print(costs["rider_cost_per_order"].describe())

print("\n--- Highest Rider Cost Hour ---")
print(costs.loc[
    costs["rider_cost_per_order"].idxmax()
])

print("\n--- Lowest Rider Cost Hour ---")
print(costs.loc[
    costs["rider_cost_per_order"].idxmin()
])