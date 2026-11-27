
import pandas as pd
from pathlib import Path

# Find the main project folder
project_dir = Path(__file__).resolve().parent.parent

# Load the original dataset
df = pd.read_csv(project_dir / "data" / "superstore_sales.csv")

print("Original dataset shape:", df.shape)

# 1. Remove extra spaces from column names
df.columns = df.columns.str.strip()

# 2. Remove completely duplicated rows
duplicate_count = df.duplicated().sum()
print("Duplicate rows found:", duplicate_count)

df = df.drop_duplicates()

# 3. Convert date columns into proper dates
for column in ["Order Date", "Ship Date"]:
    if column in df.columns:
        df[column] = pd.to_datetime(
            df[column], errors="coerce"
        )

# 4. Convert numeric columns into numbers
numeric_columns = [
    "Sales", "Profit", "Quantity", "Discount"
]

for column in numeric_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

# 5. Report missing values before deciding how to handle them
print("\nMissing values after type conversion:")
print(df.isnull().sum())

# 6. Check the cleaned data
print("\nCleaned dataset shape:", df.shape)
print("\nData types:")
print(df.dtypes)

# 7. Save a separate cleaned file
output_path = project_dir / "data" / "sales_cleaned.csv"
df.to_csv(output_path, index=False)

print("\nCleaned file saved to:", output_path)
