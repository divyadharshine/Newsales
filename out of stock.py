import matplotlib.pyplot as plt
import pandas as pd

# Step 1: Raw data
data = [
    ('Beauty', 3, 'November'), ('Clothing', 2, 'February'), ('Electronics', 1, 'January'),
    ('Clothing', 1, 'May'), ('Beauty', 2, 'May'), ('Beauty', 1, 'April'), ('Clothing', 2, 'March'),
    ('Electronics', 4, 'February'), ('Electronics', 2, 'December'), ('Clothing', 4, 'October'),
    ('Clothing', 2, 'February'), ('Beauty', 3, 'October'), ('Electronics', 3, 'August'),
    ('Clothing', 4, 'January'), ('Electronics', 4, 'January'), ('Clothing', 3, 'February'),
    ('Clothing', 4, 'April'), ('Electronics', 2, 'April'), ('Clothing', 2, 'September'),
    ('Clothing', 3, 'November'), ('Beauty', 1, 'January'), ('Clothing', 2, 'October'),
    ('Clothing', 4, 'April'), ('Clothing', 1, 'November'), ('Beauty', 1, 'December'),
    ('Electronics', 2, 'October'), ('Beauty', 2, 'August'), ('Beauty', 1, 'April'),
    ('Electronics', 1, 'August'), ('Beauty', 3, 'October'), ('Electronics', 4, 'May'),
    ('Beauty', 3, 'January'), ('Electronics', 2, 'March'), ('Clothing', 3, 'December'),
    ('Beauty', 3, 'August'), ('Beauty', 3, 'June'), ('Beauty', 3, 'May'), ('Beauty', 4, 'March'),
    ('Clothing', 4, 'April'), ('Beauty', 1, 'June'), ('Clothing', 2, 'February'),
    ('Clothing', 3, 'February'), ('Clothing', 1, 'July'), ('Clothing', 1, 'February'),
    ('Electronics', 1, 'July'), ('Electronics', 4, 'June'), ('Beauty', 3, 'November'),
    ('Electronics', 3, 'May'), ('Electronics', 2, 'January'), ('Beauty', 3, 'August'),
    ('Beauty', 3, 'October'), ('Beauty', 1, 'March'), ('Electronics', 2, 'July'),
    ('Electronics', 3, 'February'), ('Beauty', 4, 'October'), ('Clothing', 3, 'May'),
    ('Beauty', 1, 'November'), ('Clothing', 4, 'November'), ('Clothing', 1, 'July'),
    ('Beauty', 3, 'October'), ('Beauty', 4, 'April'), ('Beauty', 2, 'December'),
    ('Electronics', 2, 'February'), ('Clothing', 4, 'January'), ('Electronics', 4, 'December'),
    ('Electronics', 1, 'April'), ('Beauty', 4, 'May'), ('Electronics', 1, 'February'),
    ('Beauty', 3, 'April'), ('Clothing', 1, 'February'), ('Beauty', 4, 'July'),
    ('Electronics', 4, 'May'), ('Electronics', 3, 'August'), ('Beauty', 4, 'November'),
    ('Beauty', 4, 'July'), ('Electronics', 2, 'March'), ('Clothing', 2, 'July'),
    ('Clothing', 3, 'July'), ('Beauty', 1, 'April'), ('Clothing', 2, 'December'),
    ('Electronics', 1, 'May'), ('Beauty', 4, 'December'), ('Electronics', 2, 'December'),
    ('Electronics', 3, 'November'), ('Clothing', 3, 'February'), ('Beauty', 3, 'November'),
    ('Beauty', 2, 'November'), ('Clothing', 1, 'March'), ('Electronics', 4, 'October'),
    ('Electronics', 1, 'May'), ('Electronics', 1, 'March'), ('Electronics', 4, 'August'),
    ('Beauty', 4, 'July'), ('Beauty', 2, 'May'), ('Clothing', 2, 'November'),
    ('Clothing', 2, 'December'), ('Beauty', 2, 'October'), ('Beauty', 2, 'April'),
    ('Electronics', 4, 'December'), ('Electronics', 1, 'June'), ('Clothing', 2, 'January')
]

# Step 2: Create DataFrame
df = pd.DataFrame(data, columns=["Category", "Quantity", "Month"])

# Step 3: Pivot the data to get Quantity by Category and Month
pivot = df.pivot_table(index='Month', columns='Category', values='Quantity', aggfunc='sum', fill_value=0)

# Step 4: Reorder months for consistent display
month_order = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']
pivot = pivot.reindex(month_order)

# Step 5: Plot stacked bar chart
pivot.plot(kind='bar', stacked=True, figsize=(12, 6))

# Styling

plt.title("Total Quantity by Category per Month")
plt.xlabel("Month")
plt.ylabel("Total Quantity")
plt.xticks(rotation=45)
plt.legend(title='Category')
plt.tight_layout()
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.savefig("out_of_stock.png")
plt.show()
