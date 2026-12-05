
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values
from getpass import getpass
from pathlib import Path

# 1. PostgreSQL connection details
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "ecommerce_analytics"
DB_USER = "postgres"
DB_PASSWORD = getpass("Enter PostgreSQL password: ")

# 2. CSV file path
CSV_FILE = Path(
    r"C:\Users\DELL\Desktop\Customer Behaviour, Purchase Value & Repeat-Purchase Analytics\clean_dataset\clean_datasetcustomer_profiles.csv"
)

# 3. Read CSV
df = pd.read_csv(CSV_FILE)

# 4. Prepare data
integer_columns = [
    "purchase_records",
    "total_quantity",
    "distinct_purchase_dates",
    "rfm_recency",
    "rfm_frequency",
    "r_score",
    "f_score",
    "m_score",
    "rfm_score"
]

for col in integer_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce").apply(
        lambda x: None if pd.isna(x) else int(x)
    )

df["rfm_reference_date"] = pd.to_datetime(
    df["rfm_reference_date"], errors="coerce"
).dt.date

df = df.astype(object).where(pd.notna(df), None)

# 5. Connect to PostgreSQL
conn = None

try:
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

    cursor = conn.cursor()

    print("Connected to PostgreSQL successfully!")

    # 6. Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS public.customer_profiles (
            survey_response_id TEXT PRIMARY KEY,
            purchase_records BIGINT NOT NULL,
            total_quantity BIGINT NOT NULL,
            total_purchase_value NUMERIC(16,2) NOT NULL,
            avg_purchase_value NUMERIC(14,2) NOT NULL,
            distinct_purchase_dates INTEGER NOT NULL,
            purchase_type TEXT NOT NULL,
            rfm_reference_date DATE,
            rfm_recency INTEGER,
            rfm_frequency BIGINT,
            rfm_monetary NUMERIC(16,2),
            r_score SMALLINT,
            f_score SMALLINT,
            m_score SMALLINT,
            rfm_score SMALLINT,
            rfm_segment TEXT
        );
    """)

    # 7. Insert CSV data
    columns = [
        "survey_response_id",
        "purchase_records",
        "total_quantity",
        "total_purchase_value",
        "avg_purchase_value",
        "distinct_purchase_dates",
        "purchase_type",
        "rfm_reference_date",
        "rfm_recency",
        "rfm_frequency",
        "rfm_monetary",
        "r_score",
        "f_score",
        "m_score",
        "rfm_score",
        "rfm_segment"
    ]

    records = list(
        df[columns].itertuples(index=False, name=None)
    )

    cursor.execute("TRUNCATE TABLE public.customer_profiles;")

    insert_query = """
        INSERT INTO public.customer_profiles (
            survey_response_id,
            purchase_records,
            total_quantity,
            total_purchase_value,
            avg_purchase_value,
            distinct_purchase_dates,
            purchase_type,
            rfm_reference_date,
            rfm_recency,
            rfm_frequency,
            rfm_monetary,
            r_score,
            f_score,
            m_score,
            rfm_score,
            rfm_segment
        ) VALUES %s
    """

    execute_values(cursor, insert_query, records, page_size=1000)

    conn.commit()

    print("Customer profiles table created successfully!")
    print("Total rows imported:", len(records))

    cursor.close()

except Exception as e:
    if conn:
        conn.rollback()
    print("Error:", e)

finally:
    if conn:
        conn.close()
        print("PostgreSQL connection closed.")
