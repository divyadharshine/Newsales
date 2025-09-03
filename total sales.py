import matplotlib.pyplot as plt
from decimal import Decimal

# Step 1: Data
data = [
    ('January', Decimal('4440.00')),
    ('February', Decimal('5975.00')),
    ('March', Decimal('1750.00')),
    ('April', Decimal('1625.00')),
    ('May', Decimal('7955.00')),
    ('June', Decimal('2180.00')),
    ('July', Decimal('4380.00')),
    ('August', Decimal('2765.00')),
    ('September', Decimal('50.00')),
    ('October', Decimal('5620.00')),
    ('November', Decimal('6420.00')),
    ('December', Decimal('5060.00')),
]

# Step 2: Separate months and revenues
months = [item[0] for item in data]
revenues = [float(item[1]) for item in data]  # Convert Decimal to float

# Step 3: Plot
plt.figure(figsize=(12, 6))
plt.bar(months, revenues, color='skyblue')

# Step 4: Styling
plt.title('Monthly Revenue')
plt.xlabel('Month')
plt.ylabel('Revenue (₹)')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("total_sales.png")

# Step 5: Show plot
plt.show()
