import matplotlib.pyplot as plt
from decimal import Decimal

# Step 1: Your data
data = [
    ('Kolkata', 10, Decimal('6350.00')),
    ('Hyderabad', 10, Decimal('5785.00')),
    ('Chennai', 10, Decimal('5610.00')),
    ('Jaipur', 10, Decimal('5425.00')),
    ('Ahmedabad', 10, Decimal('5350.00')),
    ('Delhi', 10, Decimal('4885.00')),
    ('Bangalore', 10, Decimal('4390.00')),
    ('Pune', 10, Decimal('4205.00')),
    ('Mumbai', 10, Decimal('2925.00')),
    ('Lucknow', 9, Decimal('2665.00')),
    (None, 2, Decimal('630.00'))  # Will skip this
]

# Step 2: Filter out None cities
filtered_data = [(city, orders, float(revenue)) for city, orders, revenue in data if city is not None]

# Step 3: Split into components
cities = [x[0] for x in filtered_data]
orders = [x[1] for x in filtered_data]
revenues = [x[2] for x in filtered_data]

# Step 4: Plot
plt.figure(figsize=(12, 6))
bars = plt.bar(cities, revenues, color='skyblue')
plt.title("Total Revenue by City")
plt.xlabel("City")
plt.ylabel("Total Revenue (₹)")
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.6)

# Step 5: Add number of orders as text labels on top of each bar
for bar, order in zip(bars, orders):
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 100, f"{order} orders",
             ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig("city_highest.png")
plt.show()
