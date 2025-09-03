import matplotlib.pyplot as plt

# Raw repeated data
data = [
    ('Beauty', 97),
    ('Electronics', 78),
    ('Clothing', 78),
    ('Beauty', 97),
    ('Electronics', 78),
    ('Clothing', 78)
]

# Step 1: Aggregate values by category
from collections import defaultdict

category_totals = defaultdict(int)
for category, value in data:
    category_totals[category] += value

# Step 2: Prepare data for plotting
categories = list(category_totals.keys())
values = list(category_totals.values())

# Step 3: Plot
plt.figure(figsize=(8, 5))
plt.bar(categories, values)
plt.title("Category Totals")
plt.xlabel("Category")
plt.ylabel("Value")
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("best-selling.png")
plt.show()
