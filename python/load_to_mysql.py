
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# Get the main project folder
project_dir = Path(__file__).resolve().parent.parent

#Load database credentials
load_dotenv(project_dir / ".env")

#Read the cleaned CSV file
csv_path = project_dir / "data" / "sales_cleaned.csv"
df = pd.read_csv(csv_path)

#Create MySQL connection
connection_url = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME", "sales_analysis"),
)

engine = create_engine(connection_url)

# Load data into MySQL
df.to_sql(
    name="sales",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully!")
print("Total records:", len(df))

engine.dispose()
