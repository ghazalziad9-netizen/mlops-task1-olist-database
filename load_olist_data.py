"""
Load Olist CSV files into PostgreSQL database.

What this script does:
1. Connects to the PostgreSQL database running in Docker
2. Finds every .csv file in the dataset folder
3. Reads each CSV into a pandas DataFrame
4. Creates a table (named after the file) and loads the data into it

Run it with:  python load_olist_data.py
"""

import os
import glob
import pandas as pd
from sqlalchemy import create_engine

# -----------------------------
# 1. CONFIGURATION - edit these if needed
# -----------------------------
CSV_FOLDER = r"C:\Users\asus\Downloads\archive (3)"

DB_USER = "postgres"
DB_PASSWORD = "olist123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "olist_db"

# -----------------------------
# 2. CONNECT TO THE DATABASE
# -----------------------------
connection_string = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(connection_string)

print(f"Connecting to database '{DB_NAME}' on {DB_HOST}:{DB_PORT} ...")
with engine.connect() as conn:
    print("Connected successfully!\n")

# -----------------------------
# 3. FIND ALL CSV FILES
# -----------------------------
csv_files = glob.glob(os.path.join(CSV_FOLDER, "*.csv"))

if not csv_files:
    print(f"No CSV files found in: {CSV_FOLDER}")
    print("Double check the CSV_FOLDER path above.")
    exit()

print(f"Found {len(csv_files)} CSV file(s):")
for f in csv_files:
    print(f"  - {os.path.basename(f)}")
print()

# -----------------------------
# 4. LOAD EACH CSV INTO ITS OWN TABLE
# -----------------------------
for csv_path in csv_files:
    file_name = os.path.basename(csv_path)

    # table name = file name without "olist_" prefix and "_dataset.csv" suffix
    table_name = file_name.replace("olist_", "").replace("_dataset.csv", "").replace(".csv", "")

    print(f"Loading '{file_name}' -> table '{table_name}' ...")

    # Read CSV into a DataFrame
    df = pd.read_csv(csv_path)
    print(f"   Rows: {len(df)}, Columns: {list(df.columns)}")

    # Write DataFrame to PostgreSQL
    # if_exists="replace" -> drops and recreates the table each time you run the script
    df.to_sql(table_name, engine, if_exists="replace", index=False)

    print(f"   Done: {table_name}\n")

print("All CSV files loaded successfully into the database!")