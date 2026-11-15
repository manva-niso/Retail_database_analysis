import pandas as pd
import os

src_csv = r"V:\Projects\avoloka_project\Retail_Master_Data.csv"
dst_csv = r"V:\Projects\avoloka_project\Retail_Master_Data_Cleaned.csv"

df = pd.read_csv(src_csv)

# Fill product unclassified
df["DEPARTMENT"] = df["DEPARTMENT"].fillna("MISC")
df["COMMODITY_DESC"] = df["COMMODITY_DESC"].fillna("MISCELLANEOUS")
df["SUB_COMMODITY_DESC"] = df["SUB_COMMODITY_DESC"].fillna("MISCELLANEOUS")

# Fill demographic nulls with explicit 'Unknown'
df["AGE_DESC"] = df["AGE_DESC"].fillna("Unknown")
df["MARITAL_STATUS_CODE"] = df["MARITAL_STATUS_CODE"].fillna("U")
df["INCOME_DESC"] = df["INCOME_DESC"].fillna("Unknown")
df["HOMEOWNER_DESC"] = df["HOMEOWNER_DESC"].fillna("Unknown")
df["HH_COMP_DESC"] = df["HH_COMP_DESC"].fillna("Unknown")
df["HOUSEHOLD_SIZE_DESC"] = df["HOUSEHOLD_SIZE_DESC"].fillna("Unknown")
df["KID_CATEGORY_DESC"] = df["KID_CATEGORY_DESC"].fillna("None/Unknown")

# Verify 0 nulls remain
assert df.isnull().sum().sum() == 0, "Still has nulls!"
print("Verified: 0 empty cells remain!")

df.to_csv(dst_csv, index=False)
sz = os.path.getsize(dst_csv)
print(f"Created {dst_csv}: {sz:,d} bytes ({sz/(1024*1024):.2f} MB)")
