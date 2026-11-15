-- ====================================================================
-- Dunnhumby Retail Journey PostgreSQL Schema & B-Tree Indexes
-- Target Database: PostgreSQL 18+ (Neon Cloud Serverless)
-- ====================================================================

CREATE TABLE IF NOT EXISTS campaign_desc (
    description VARCHAR(50),
    campaign INT PRIMARY KEY,
    start_day INT,
    end_day INT
);

CREATE TABLE IF NOT EXISTS campaign_table (
    description VARCHAR(50),
    household_key INT,
    campaign INT
);

CREATE TABLE IF NOT EXISTS coupon_redempt (
    household_key INT,
    day INT,
    coupon_upc BIGINT,
    campaign INT
);

CREATE TABLE IF NOT EXISTS hh_demographic (
    age_desc VARCHAR(50),
    marital_status_code VARCHAR(10),
    income_desc VARCHAR(50),
    homeowner_desc VARCHAR(50),
    hh_comp_desc VARCHAR(100),
    household_size_desc VARCHAR(50),
    kid_category_desc VARCHAR(50),
    household_key INT PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS coupon (
    coupon_upc BIGINT,
    product_id BIGINT,
    campaign INT
);

CREATE TABLE IF NOT EXISTS product (
    product_id BIGINT PRIMARY KEY,
    manufacturer BIGINT,
    department VARCHAR(100),
    brand VARCHAR(50),
    commodity_desc VARCHAR(100),
    sub_commodity_desc VARCHAR(100),
    curr_size_of_product VARCHAR(100)
);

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

CREATE TABLE IF NOT EXISTS causal_data (
    product_id BIGINT,
    store_id INT,
    week_no INT,
    display VARCHAR(20),
    mailer VARCHAR(20)
);

-- ====================================================================
-- Performance Indexes for Analytical Groupings & Multi-Table Joins
-- ====================================================================

CREATE INDEX IF NOT EXISTS idx_trans_hh ON transaction_data(household_key);
CREATE INDEX IF NOT EXISTS idx_trans_prod ON transaction_data(product_id);
CREATE INDEX IF NOT EXISTS idx_trans_week ON transaction_data(week_no);
CREATE INDEX IF NOT EXISTS idx_trans_day ON transaction_data(day);
CREATE INDEX IF NOT EXISTS idx_camp_hh ON campaign_table(household_key);
CREATE INDEX IF NOT EXISTS idx_camp_num ON campaign_table(campaign);
CREATE INDEX IF NOT EXISTS idx_prod_dept ON product(department);
CREATE INDEX IF NOT EXISTS idx_prod_brand ON product(brand);
CREATE INDEX IF NOT EXISTS idx_hh_income ON hh_demographic(income_desc);
