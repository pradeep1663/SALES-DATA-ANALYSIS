
import pandas as pd
import matplotlib.pyplot as plt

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

# 6. DATA PREPARATION

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

# ------- CALCULATE DATA FOR VISUALIZATION
# ANALYSIS 1: SALES BY CATEGORY

category_sales = df.groupby("Category")["Sales"].sum()


# ANALYSIS 2: MONTHLY SALES

df["YEAR_MONTH"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("YEAR_MONTH")["Sales"].sum()

# CHART 1: SALES BY CATEGORY

plt.figure(figsize=(8, 5))

plt.bar(category_sales.index, category_sales.values)

plt.title("Total Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")

for i, value in enumerate(category_sales.values):
    plt.text(i, value, f"{value:,.0f}", ha="center", va="bottom")

plt.savefig("charts/sales_by_category.png")

# CHART 2: MONTHLY SALES

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("charts/monthly_sales.png")

# CHART 3: PROFIT BY CATEGORY


category_profit = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8, 5))

plt.bar(category_profit.index, category_profit.values)

plt.title("Total Profit by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Profit")

for i, value in enumerate(category_profit.values):
    plt.text(i, value, f"{value:,.0f}", ha="center", va="bottom")

plt.savefig("charts/profit_by_category.png")

# CHART 4: SALES BY REGION

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))

plt.bar(region_sales.index, region_sales.values)

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

for i, value in enumerate(region_sales.values):
    plt.text(i, value, f"{value:,.0f}", ha="center", va="bottom")

plt.savefig("charts/sales_by_region.png")

# CHART 5: PROFIT BY REGION

region_profit = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(8, 5))

plt.bar(region_profit.index, region_profit.values)

plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")

for i, value in enumerate(region_profit.values):
    plt.text(i, value, f"{value:,.0f}", ha="center", va="bottom")

plt.savefig("charts/profit_by_region.png")

# CHART 6: SALES BY CUSTOMER SEGMENT

segment_sales = df.groupby("Segment")["Sales"].sum()

plt.figure(figsize=(8, 6))

plt.pie(
    segment_sales.values,
    labels=segment_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Customer Segment")

plt.savefig("charts/sales_by_segment.png")

# CHART 7: TOP 10 SUBCATEGORIES BY PROFIT

top_10_profit = (
    df.groupby("Sub-Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))

plt.barh(top_10_profit.index, top_10_profit.values)

plt.title("Top 10 Subcategories by Profit")
plt.xlabel("Total Profit")
plt.ylabel("Sub-Category")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig("charts/top_10_subcategories_profit.png")

# DISPLAY ALL CHARTS IN SEPARATE WINDOWS


plt.show()
# CLOSE MYSQL CONNECTION
engine.dispose()
