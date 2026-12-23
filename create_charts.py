
import matplotlib.pyplot as plt
import os

# Create output folder
os.makedirs("visualizations", exist_ok=True)


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        f"visualizations/{filename}",
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()
    print(f"Saved: {filename}")


# 1. Day vs Night Contribution Margin
periods = ["Day", "Night"]
margins = [94.88, -25.62]

plt.figure(figsize=(8, 5))
bars = plt.bar(periods, margins)
plt.axhline(0, color="black", linewidth=0.8)
plt.title("Day vs Night Contribution Margin per Order")
plt.ylabel("Contribution Margin (₹)")

for bar, value in zip(bars, margins):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value + (3 if value >= 0 else -7),
        f"₹{value:.2f}",
        ha="center",
        va="bottom" if value >= 0 else "top"
    )

save_chart("contribution_margin.png")


# 2. Day vs Night Average Order Value
aov = [575.30, 475.08]

plt.figure(figsize=(8, 5))
bars = plt.bar(periods, aov)
plt.title("Day vs Night Average Order Value")
plt.ylabel("Average Order Value (₹)")

for bar, value in zip(bars, aov):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value + 8,
        f"₹{value:.2f}",
        ha="center"
    )

save_chart("average_order_value.png")


# 3. Net GMV by City
cities = ["Bengaluru", "Mumbai", "Gurugram", "Hyderabad"]
gmv = [32123771.74, 29164027.49, 17017372.66, 16815852.52]

plt.figure(figsize=(9, 5))
bars = plt.bar(cities, gmv)
plt.title("Net GMV by City")
plt.ylabel("Net GMV (₹)")
plt.xticks(rotation=15)

for bar, value in zip(bars, gmv):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value + 300000,
        f"₹{value / 10000000:.2f} Cr",
        ha="center"
    )

save_chart("net_gmv_by_city.png")


# 4. Day vs Night Refund Rate
refund_rates = [1.81, 2.72]

plt.figure(figsize=(8, 5))
bars = plt.bar(periods, refund_rates)
plt.title("Day vs Night Refund Rate")
plt.ylabel("Refund Rate (%)")

for bar, value in zip(bars, refund_rates):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value + 0.05,
        f"{value:.2f}%",
        ha="center"
    )

save_chart("refund_rate.png")


# 5. Free Delivery Experiment
groups = ["Control", "Free Delivery"]
orders_per_customer = [0.6501, 0.7467]

plt.figure(figsize=(8, 5))
bars = plt.bar(groups, orders_per_customer)
plt.title("Free Delivery Experiment")
plt.ylabel("Night Orders per Assigned Customer")

for bar, value in zip(bars, orders_per_customer):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value + 0.01,
        f"{value:.4f}",
        ha="center"
    )

save_chart("free_delivery_experiment.png")


print("\nAll 5 visualizations created successfully!")
