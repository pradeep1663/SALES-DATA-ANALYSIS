
import pandas as pd

# Load the CSV file
df = pd.read_csv("data/superstore_sales.csv")

# Display the first 5 rows
print("\n--- First 5 Rows ---")
print(df.head())

# Check the number of rows and columns
print("\n--- Dataset Shape ---")
print(df.shape)

# Display all column names
print("\n--- Column Names ---")
print(df.columns.tolist())

# Check column data types and non-null values
print("\n--- Dataset Information ---")
df.info()

# Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Check duplicate rows
print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())

# View basic statistics for numeric columns
print("\n--- Statistical Summary ---")
print(df.describe())
