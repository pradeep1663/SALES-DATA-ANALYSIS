
import pandas as pd
from sqlalchemy import create_engine, URL
from dotenv import load_dotenv
import os

load_dotenv()

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)


query = "SELECT * FROM sales"

df = pd.read_sql(query, engine)

print("\n========== FIRST 5 RECORDS ==========")
print(df.head())

print("\n========== DATASET INFORMATION ==========")
df.info()

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

# TOTAL SALES BY CATEGORY

category_sales = df.groupby("Category")["Sales"].sum()

category_sales = category_sales.sort_values(ascending=False)

print("\n========== TOTAL SALES BY CATEGORY ==========")
print(category_sales)

# TOTAL PROFIT BY CATEGORY

category_profit = df.groupby("Category")["Profit"].sum()

category_profit = category_profit.sort_values(ascending=False)

print("\n========== TOTAL PROFIT BY CATEGORY ==========")
print(category_profit)

# TOTAL SALES BY REGION

region_sales = df.groupby("Region")["Sales"].sum()

region_sales = region_sales.sort_values(ascending=False)

print("\n========== TOTAL SALES BY REGION ==========")
print(region_sales)

# TOTAL PROFIT BY REGION

region_profit = df.groupby("Region")["Profit"].sum()

region_profit = region_profit.sort_values(ascending=False)

print("\n========== TOTAL PROFIT BY REGION ==========")
print(region_profit)


# SALES BY CUSTOMER SEGMENT

segment_sales = df.groupby("Segment")["Sales"].sum()

segment_sales = segment_sales.sort_values(ascending=False)

print("\n========== SALES BY CUSTOMER SEGMENT ==========")
print(segment_sales)

# MONTHLY SALES ANALYSIS

# Convert Order Date into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

# Check date conversion
print("\nNew data type:")
print(df["Order Date"].dtype)

# Extract year and month
df["YEAR_MONTH"] = df["Order Date"].dt.to_period("M")

# Calculate monthly sales
monthly_sales = df.groupby("YEAR_MONTH")["Sales"].sum()

monthly_sales = monthly_sales.sort_values(ascending=True)

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)


# ANALYSIS 7: YEARLY SALES ANALYSIS

yearly_sales = df.groupby(df["Order Date"].dt.year)["Sales"].sum()

yearly_sales = yearly_sales.sort_values(ascending=False)

print("\n========== YEARLY SALES ==========")
print(yearly_sales)


# ANALYSIS 8: TOP 10 SUBCATEGORIES BY PROFIT

subcategory_profit = df.groupby(
    ["Category", "Sub-Category"]
)["Profit"].sum()

subcategory_profit = subcategory_profit.sort_values(
    ascending=False
)

print("\n========== TOP 10 SUBCATEGORIES BY PROFIT ==========")
print(subcategory_profit.head(10))


# ==================================================
# 7. CLOSE MYSQL DATABASE CONNECTION
# ==================================================

engine.dispose()

print("\nMySQL connection closed successfully.")
