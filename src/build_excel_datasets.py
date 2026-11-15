import os
import pandas as pd
import time

ORIG_DIR = r"V:\Projects\avoloka_project\Entire_dataset"
SAMP_DIR = r"V:\Projects\avoloka_project\data_sampled_98mb"

OUT_MULTI_XLSX = r"V:\Projects\avoloka_project\dunnhumby_all_sampled.xlsx"
OUT_SINGLE_XLSX = r"V:\Projects\avoloka_project\Retail_Master_Data.xlsx"
OUT_SINGLE_CSV = r"V:\Projects\avoloka_project\Retail_Master_Data.csv"

def build_master_dataset():
    print("Loading data...")
    t0 = time.time()
    
    # 1. Transactions (299,787 rows, evenly sampled from 2.6M rows)
    df_trans = pd.read_csv(os.path.join(SAMP_DIR, "transaction_data.csv"))
    print(f"Loaded {len(df_trans):,d} transactions ({time.time()-t0:.1f}s)")
    
    # 2. Products (Full 92k catalog for 100% match)
    df_prod = pd.read_csv(os.path.join(ORIG_DIR, "product.csv"))
    for col in ["DEPARTMENT", "BRAND", "COMMODITY_DESC", "SUB_COMMODITY_DESC"]:
        df_prod[col] = df_prod[col].astype(str).str.strip()
    print(f"Loaded {len(df_prod):,d} products")
    
    # 3. Demographics (801 households)
    df_demo = pd.read_csv(os.path.join(ORIG_DIR, "hh_demographic.csv"))
    for col in ["AGE_DESC", "MARITAL_STATUS_CODE", "INCOME_DESC", "HOMEOWNER_DESC", "HH_COMP_DESC"]:
        df_demo[col] = df_demo[col].astype(str).str.strip()
    print(f"Loaded {len(df_demo):,d} demographics")
    
    # 4. Master Enriched Table (Transactions + Products + Demographics)
    print("Joining master dataset...")
    df_master = df_trans.merge(
        df_prod[["PRODUCT_ID", "DEPARTMENT", "BRAND", "COMMODITY_DESC", "SUB_COMMODITY_DESC"]],
        on="PRODUCT_ID",
        how="left"
    )
    df_master = df_master.merge(
        df_demo,
        on="household_key",
        how="left"
    )
    print(f"Master dataset ready: {len(df_master):,d} rows, {len(df_master.columns)} columns")
    
    # Save standalone CSV
    print(f"Saving standalone CSV: {OUT_SINGLE_CSV}...")
    df_master.to_csv(OUT_SINGLE_CSV, index=False)
    csv_sz = os.path.getsize(OUT_SINGLE_CSV)
    print(f"Saved CSV: {csv_sz:,d} bytes ({csv_sz/(1024*1024):.2f} MB)")
    
    # Save standalone Single-Sheet Excel
    print(f"Saving standalone Excel: {OUT_SINGLE_XLSX}...")
    t_start = time.time()
    with pd.ExcelWriter(OUT_SINGLE_XLSX, engine="xlsxwriter") as writer:
        df_master.to_excel(writer, sheet_name="Retail_Master_Data", index=False)
    single_sz = os.path.getsize(OUT_SINGLE_XLSX)
    print(f"Saved Single-Sheet Excel: {single_sz:,d} bytes ({single_sz/(1024*1024):.2f} MB) in {time.time()-t_start:.1f}s")
    
    # 5. Causal data sampled to 500,000 rows (evenly strided from 4.2M sampled rows)
    print("Sampling causal_data to 500,000 rows for Excel sheet...")
    causal_src = os.path.join(SAMP_DIR, "causal_data.csv")
    causal_rows = []
    # Total lines in causal_data.csv is ~4,248,564. Stride by ~8.5 to get ~500k rows
    stride = 8.4971
    acc = 0.5
    with open(causal_src, "r", encoding="utf-8") as f:
        header = f.readline().strip().split(",")
        count = 0
        for line in f:
            acc += 1.0
            if acc >= stride:
                acc -= stride
                causal_rows.append(line.strip().split(","))
                count += 1
                if count >= 500000:
                    break
    df_causal_sample = pd.DataFrame(causal_rows, columns=header)
    for num_col in ["PRODUCT_ID", "STORE_ID", "WEEK_NO"]:
        df_causal_sample[num_col] = pd.to_numeric(df_causal_sample[num_col], errors="coerce")
    print(f"Sampled causal rows: {len(df_causal_sample):,d}")
    
    # Other tables
    df_camp_desc = pd.read_csv(os.path.join(ORIG_DIR, "campaign_desc.csv"))
    df_camp_table = pd.read_csv(os.path.join(ORIG_DIR, "campaign_table.csv"))
    df_coupon = pd.read_csv(os.path.join(SAMP_DIR, "coupon.csv"))
    df_coupon_redempt = pd.read_csv(os.path.join(ORIG_DIR, "coupon_redempt.csv"))
    
    # Save Multi-Sheet Excel Workbook
    print(f"\nBuilding Multi-Sheet Workbook: {OUT_MULTI_XLSX}...")
    t_multi = time.time()
    with pd.ExcelWriter(OUT_MULTI_XLSX, engine="xlsxwriter") as writer:
        print("  -> Writing Sheet 1: Retail_Master_Data (299k rows)...")
        df_master.to_excel(writer, sheet_name="Retail_Master_Data", index=False)
        
        print("  -> Writing Sheet 2: transaction_data (299k rows)...")
        df_trans.to_excel(writer, sheet_name="transaction_data", index=False)
        
        print(f"  -> Writing Sheet 3: product ({len(df_prod):,d} rows)...")
        df_prod.to_excel(writer, sheet_name="product", index=False)
        
        print(f"  -> Writing Sheet 4: causal_data ({len(df_causal_sample):,d} rows)...")
        df_causal_sample.to_excel(writer, sheet_name="causal_data", index=False)
        
        print(f"  -> Writing Sheet 5: hh_demographic ({len(df_demo):,d} rows)...")
        df_demo.to_excel(writer, sheet_name="hh_demographic", index=False)
        
        print(f"  -> Writing Sheet 6: campaign_table ({len(df_camp_table):,d} rows)...")
        df_camp_table.to_excel(writer, sheet_name="campaign_table", index=False)
        
        print(f"  -> Writing Sheet 7: coupon ({len(df_coupon):,d} rows)...")
        df_coupon.to_excel(writer, sheet_name="coupon", index=False)
        
        print(f"  -> Writing Sheet 8: coupon_redempt ({len(df_coupon_redempt):,d} rows)...")
        df_coupon_redempt.to_excel(writer, sheet_name="coupon_redempt", index=False)
        
        print(f"  -> Writing Sheet 9: campaign_desc ({len(df_camp_desc):,d} rows)...")
        df_camp_desc.to_excel(writer, sheet_name="campaign_desc", index=False)
        
    multi_sz = os.path.getsize(OUT_MULTI_XLSX)
    print(f"\n==========================================")
    print(f"Multi-Sheet Excel Created: {OUT_MULTI_XLSX}")
    print(f"Size: {multi_sz:,d} bytes ({multi_sz/(1024*1024):.2f} MB)")
    print(f"Time: {time.time()-t_multi:.1f}s")
    print(f"Under 100 MB? {multi_sz < 100*1024*1024}")
    print(f"==========================================")

if __name__ == "__main__":
    build_master_dataset()
