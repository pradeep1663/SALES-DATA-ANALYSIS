
import pandas as pd
from sqlalchemy import create_engine, URL
from dotenv import load_dotenv
import os

# Step 1: Load environment variables
load_dotenv()

# Step 2: Get database credentials
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

# Step 3: Create database connection
engine = create_engine(connection_url)

# Step 4: Retrieve data from MySQL
query = "SELECT * FROM sales"
df = pd.read_sql(query, engine)

# Step 5: Display the data
print(df.head())

# Step 6: Display total records
print("Total Records:", len(df))

# Step 7: Close the connection
engine.dispose()
