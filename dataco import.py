import pandas as pd
from sqlalchemy import create_engine, URL

# STEP 1: Read the cleaned CSV file

file_path = r"D:\Data Analytics project\final data\DataCo_Cleaned.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("CSV loaded successfully!")
print("Dataset shape:", df.shape)

# STEP 2: MySQL connection details

username = "root"
password = input("Enter your MySQL password: ")

connection_url = URL.create(
    "mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="dataco_project"
)

engine = create_engine(connection_url)

# STEP 3: Import dataset into MySQL

try:
    df.to_sql(
        name="dataco_cleaned",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000
    )

    print("Dataset imported successfully!")

    # STEP 4: Verify imported records

    with engine.connect() as conn:

        result = pd.read_sql_query(
            "SELECT COUNT(*) AS total_records FROM dataco_cleaned",
            conn
        )

        print("\nMySQL Record Count:")
        print(result)

        # STEP 5: Check table columns

        columns = pd.read_sql_query(
            "DESCRIBE dataco_cleaned",
            conn
        )

        print("\nMySQL Table Columns:")
        print(columns)

finally:
    engine.dispose()


