import pandas as pd

# Create the dictionary with the product data
data = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor'],
    'Price': [50000, 500, 1200, 10000],
    'Quantity': [10, 50, 30, 15]
}

# Create the DataFrame
df = pd.DataFrame(data)

# 1 & 2. Calculate the total value (Price * Quantity) and add it as a new column
df['Total Value'] = df['Price'] * df['Quantity']

print("1 & 2. DataFrame with the new 'Total Value' column:")
print(df)
print("-" * 30)

# 3. Find the product with the highest total value
# idxmax() finds the index of the row with the maximum value
highest_product = df.loc[df['Total Value'].idxmax()]

print("3. Product with the highest total value:")
print(highest_product[['Product', 'Total Value']])
print("-" * 30)

# 4. Calculate the overall inventory value
overall_inventory_value = df['Total Value'].sum()

print(f"4. Overall inventory value: {overall_inventory_value}")