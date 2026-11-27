# Sales Data Analysis Using Python, SQL & Power BI

## Project Overview

This project focuses on analyzing sales data using Python, MySQL, SQL, and Power BI.

The objective is to clean, process, analyze, and visualize sales data to identify business trends and generate meaningful insights that support data-driven decision-making.

## Technologies Used

- **Python:** Data cleaning, analysis, and visualization.
- **Pandas:** Data manipulation and processing.
- **Matplotlib:** Data visualization.
- **MySQL:** Data storage and management.
- **SQL:** Data analysis and business queries.
- **Power BI:** Interactive dashboards and reporting.
- **VS Code:** Development environment.

## Dataset Information

The dataset contains 9,992 sales records with the following columns:

| Column | Description |
|---|---|
| Order Date | Date of the order |
| Region | Sales region |
| State | State where the sale occurred |
| Category | Product category |
| Sub-Category | Product subcategory |
| Segment | Customer segment |
| Sales | Sales amount |
| Profit | Profit earned |
| Quantity | Quantity sold |

## Project Workflow

1. **Data Collection:** Imported the sales dataset from CSV.
2. **Data Cleaning:** Used Python and Pandas to inspect and clean the dataset.
3. **Database Integration:** Connected Python with MySQL and loaded sales data into the database.
4. **SQL Analysis:** Performed SQL queries to analyze sales, profit, categories, regions, and customer segments.
5. **Python Visualization:** Created charts using Matplotlib.
6. **Power BI Dashboard:** Developed interactive dashboards to visualize business performance.

## SQL Analysis

Performed 30+ SQL queries covering:

- Total sales and profit analysis.
- Sales by category and subcategory.
- Region-wise sales performance.
- Customer segment analysis.
- Year-wise sales trends.
- Top-performing products and categories.
- Ranking analysis using window functions.
- Common Table Expressions (CTEs).

## Key Business Insights

- Technology generated the highest sales among the three categories.
- West was the highest-performing region in sales.
- Technology generated the highest profit.
- Consumer was the leading customer segment in both sales and profit.
- November 2017 recorded the highest monthly sales.
- 2017 was the highest-performing year in sales.
- Furniture recorded the lowest profit among the three categories.

## Power BI Dashboard

The report contains two pages:

### Page 1 – Sales Overview

- Key Performance Indicators (KPIs).
- Sales by Category.
- Profit by Category.
- Sales by Region.
- Profit by Region.
- Sales by Customer Segment.

### Page 2 – Sales Trends & Analysis

- Year-wise Sales Performance.
- Top 10 Profitable Subcategories.
- Profit by Year.
- Average Sales, Average Profit, and Average Quantity.
- Interactive Region and Category slicers.

## Python Scripts

The Python folder contains:

- `clean_data.py` – Data cleaning.
- `inspect_data.py` – Dataset inspection.
- `connect_mysql.py` – MySQL connection.
- `load_to_mysql.py` – Loading data into MySQL.
- `analyze_sales.py` – Sales data analysis.
- `visualize_sales.py` – Creating visualizations.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd analysis
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install pandas sqlalchemy pymysql python-dotenv matplotlib
```

### 6. Configure MySQL

Create a `.env` file in the main project folder and configure your database credentials.

Never upload your `.env` file or database passwords to GitHub.

### 7. Run the Python scripts

```bash
python python/clean_data.py
python python/inspect_data.py
python python/connect_mysql.py
python python/load_to_mysql.py
python python/analyze_sales.py
python python/visualize_sales.py
```

Run the scripts in the appropriate order and configure the MySQL database before executing database-related scripts.

## DASHBOARDS
# 1 – Sales Overview

![Sales Overview](dashboards/sales_overview.png)

# 2 – Sales Trends & Analysis

![Sales Trends](dashboards/sales_trends.png)
## Conclusion

This project demonstrates practical skills in Python, SQL, MySQL, data cleaning, data analysis, and Power BI visualization. It helped develop the ability to transform raw sales data into meaningful business insights.