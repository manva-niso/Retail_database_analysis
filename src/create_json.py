import os
import csv
import json
import time

SRC_FOLDER = r"V:\Projects\avoloka_project\data_sampled_98mb"
OUT_FULL_JSON = r"V:\Projects\avoloka_project\dunnhumby_dataset_all.json"
OUT_CORE_JSON = r"V:\Projects\avoloka_project\dunnhumby_dataset_core.json"
OUT_JSON_DIR = r"V:\Projects\avoloka_project\data_json"

os.makedirs(OUT_JSON_DIR, exist_ok=True)

TABLES_ORDER = [
    "campaign_desc",
    "campaign_table",
    "coupon_redempt",
    "hh_demographic",
    "coupon",
    "product",
    "transaction_data",
    "causal_data"
]

def cast_val(v):
    if v == "" or v is None:
        return None
    # Quick checks for numbers
    try:
        iv = int(v)
        return iv
    except ValueError:
        try:
            fv = float(v)
            return fv
        except ValueError:
            return v.strip()

def process_table_to_json(table_name, f_out_full, is_first_table, is_core):
    csv_path = os.path.join(SRC_FOLDER, f"{table_name}.csv")
    indiv_json_path = os.path.join(OUT_JSON_DIR, f"{table_name}.json")
    
    print(f"\nProcessing {table_name}...")
    start = time.time()
    
    prefix = "  " if is_first_table else ",\n  "
    f_out_full.write(f'{prefix}"{table_name}": [\n')
    
    with open(csv_path, "r", encoding="utf-8", errors="replace") as f_in, \
         open(indiv_json_path, "w", encoding="utf-8", buffering=2*1024*1024) as f_indiv:
        
        f_indiv.write("[\n")
        
        reader = csv.reader(f_in)
        headers = [h.strip() for h in next(reader)]
        
        row_count = 0
        for row in reader:
            record = {}
            for col, val in zip(headers, row):
                record[col] = cast_val(val)
            
            line_str = json.dumps(record, separators=(",", ":"))
            
            comma = "" if row_count == 0 else ",\n"
            f_out_full.write(f"{comma}    {line_str}")
            f_indiv.write(f"{comma}  {line_str}")
            
            row_count += 1
            if row_count % 500000 == 0:
                print(f"  -> {row_count:,d} rows processed ({time.time()-start:.1f}s)...")
        
        f_out_full.write("\n  ]")
        f_indiv.write("\n]\n")
        
    print(f"  Completed {table_name}: {row_count:,d} records in {time.time()-start:.1f}s. Individual JSON: {os.path.getsize(indiv_json_path):,d} bytes")
    return row_count

def main():
    print("Starting JSON generation...")
    total_start = time.time()
    
    # 1. Generate full dataset JSON (all 8 tables, including causal_data)
    with open(OUT_FULL_JSON, "w", encoding="utf-8", buffering=4*1024*1024) as f_out:
        f_out.write("{\n")
        for idx, tbl in enumerate(TABLES_ORDER):
            process_table_to_json(tbl, f_out, is_first_table=(idx == 0), is_core=True)
        f_out.write("\n}\n")
        
    full_sz = os.path.getsize(OUT_FULL_JSON)
    print(f"\n==========================================")
    print(f"FULL JSON created: {OUT_FULL_JSON}")
    print(f"Total Size: {full_sz:,d} bytes ({full_sz/(1024*1024):.2f} MB)")
    print(f"Total Time: {time.time()-total_start:.1f}s")
    print(f"==========================================")

if __name__ == "__main__":
    main()
