import pandas as pd

# Define what we consider to be 'missing' values
missing_values = ["UNKNOWN", "ERROR"]

# load the data file, treating those strings as missing
df = pd.read_csv('dirty_cafe_sales.csv', na_values=missing_values)

# replace all 'NaN' values in the 'Payment Method' column with the string 'Missing'
df['Payment Method'] = df['Payment Method'].fillna('Missing')

# Fill missing item names with 'Unknown Item'
df['Item'] = df['Item'].fillna('Unknown Item')

# Calculate the average (mean) quantity and fill the missing values
avg_quantity = df['Quantity'].mean()
df['Quantity'] = df['Quantity'].fillna(avg_quantity)

# Calculate the average price per unit and fill the missing values
avg_price = df['Price Per Unit'].mean()
df['Price Per Unit'] = df['Price Per Unit'].fillna(avg_price)

# Recalculate Total Spent using the cleaned Quantity * Price Per Unit
df['Total Spent'] = df['Quantity'] * df['Price Per Unit']

# --- Add these two final blocks below ---

# Fill the missing locations with 'Unknown Location'
df['Location'] = df['Location'].fillna('Unknown Location')

# Remove rows that have a missing 'Transaction Date'
df = df.dropna(subset=['Transaction Date'])

# -------------------------------------

# print the counts again to verify all columns are now clean
print(df.isnull().sum())
