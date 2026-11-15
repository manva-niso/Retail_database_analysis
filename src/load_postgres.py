import os
import psycopg2
import time

CONN_STR = "postgresql://neondb_owner:npg_Smrh0UoOEF6u@ep-raspy-pine-be488frc.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require"
FOLDER = r"V:\Projects\avoloka_project\data_sampled_98mb"

TABLE_SCHEMAS = {
    "campaign_desc": """
        CREATE TABLE IF NOT EXISTS campaign_desc (
            description VARCHAR(50),
            campaign INT,
            start_day INT,
            end_day INT
        );
    """,
    "campaign_table": """
        CREATE TABLE IF NOT EXISTS campaign_table (
            description VARCHAR(50),
            household_key INT,
            campaign INT
        );
    """,
    "coupon_redempt": """
        CREATE TABLE IF NOT EXISTS coupon_redempt (
            household_key INT,
            day INT,
            coupon_upc BIGINT,
            campaign INT
        );
    """,
    "hh_demographic": """
        CREATE TABLE IF NOT EXISTS hh_demographic (
            age_desc VARCHAR(50),
            marital_status_code VARCHAR(10),
            income_desc VARCHAR(50),
            homeowner_desc VARCHAR(50),
            hh_comp_desc VARCHAR(100),
            household_size_desc VARCHAR(50),
            kid_category_desc VARCHAR(50),
            household_key INT
        );
    """,
    "coupon": """
        CREATE TABLE IF NOT EXISTS coupon (
            coupon_upc BIGINT,
            product_id BIGINT,
            campaign INT
        );
    """,
    "product": """
        CREATE TABLE IF NOT EXISTS product (
            product_id BIGINT,
            manufacturer BIGINT,
            department VARCHAR(100),
            brand VARCHAR(50),
            commodity_desc VARCHAR(100),
            sub_commodity_desc VARCHAR(100),
            curr_size_of_product VARCHAR(100)
        );
    """,
    "transaction_data": """
        CREATE TABLE IF NOT EXISTS transaction_data (
            household_key INT,
            basket_id BIGINT,
            day INT,
            product_id BIGINT,
            quantity INT,
            sales_value NUMERIC(10,2),
            store_id INT,
            retail_disc NUMERIC(10,2),
            trans_time INT,
            week_no INT,
            coupon_disc NUMERIC(10,2),
            coupon_match_disc NUMERIC(10,2)
        );
    """,
    "causal_data": """
        CREATE TABLE IF NOT EXISTS causal_data (
            product_id BIGINT,
            store_id INT,
            week_no INT,
            display VARCHAR(20),
            mailer VARCHAR(20)
        );
    """
}

def load_tables():
    conn = psycopg2.connect(CONN_STR)
    cur = conn.cursor()
    print("Connected to Neon DB successfully.")

    # Drop existing tables to start fresh
    for table in TABLE_SCHEMAS.keys():
        cur.execute(f"DROP TABLE IF EXISTS {table} CASCADE;")
    conn.commit()
    print("Cleaned up existing tables.")

    # Create tables
    for table, schema in TABLE_SCHEMAS.items():
        cur.execute(schema)
        conn.commit()
        print(f"Created table: {table}")

    # Load data using COPY
    files_order = [
        "campaign_desc",
        "campaign_table",
        "coupon_redempt",
        "hh_demographic",
        "coupon",
        "product",
        "transaction_data",
        "causal_data"
    ]

    for name in files_order:
        csv_path = os.path.join(FOLDER, f"{name}.csv")
        sz = os.path.getsize(csv_path)
        print(f"\nLoading {name} ({sz:,d} bytes)...")
        start = time.time()
        
        with open(csv_path, "r", encoding="utf-8", errors="replace") as f:
            header_line = f.readline().strip()
            cols = [c.strip().lower() for c in header_line.split(",")]
            f.seek(0)
            
            sql_copy = f"COPY {name} ({', '.join(cols)}) FROM STDIN WITH CSV HEADER"
            cur.copy_expert(sql_copy, f)
            conn.commit()

        cur.execute(f"SELECT COUNT(*) FROM {name};")
        row_count = cur.fetchone()[0]
        elapsed = time.time() - start
        print(f"  -> {name} loaded: {row_count:,d} rows in {elapsed:.1f}s")

    # Add useful indexes on primary keys and foreign keys for high performance
    print("\nCreating indexes for lightning-fast queries...")
    indexes = [
        "CREATE INDEX idx_trans_hh ON transaction_data(household_key);",
        "CREATE INDEX idx_trans_prod ON transaction_data(product_id);",
        "CREATE INDEX idx_trans_week ON transaction_data(week_no);",
        "CREATE INDEX idx_camp_hh ON campaign_table(household_key);",
        "CREATE INDEX idx_camp_num ON campaign_table(campaign);",
        "CREATE INDEX idx_prod_id ON product(product_id);",
        "CREATE INDEX idx_hh_key ON hh_demographic(household_key);",
    ]
    for idx_sql in indexes:
        start = time.time()
        cur.execute(idx_sql)
        conn.commit()
        print(f"  -> {idx_sql.split()[2]} created in {time.time()-start:.1f}s")

    # Check total database size
    cur.execute("SELECT pg_size_pretty(pg_database_size('neondb'));")
    db_size = cur.fetchone()[0]
    print(f"\nNeon Database 'neondb' Total Size: {db_size}")

    cur.close()
    conn.close()
    print("\nALL DATA SUCCESSFULLY LOADED INTO NEON POSTGRESQL!")

if __name__ == "__main__":
    load_tables()
