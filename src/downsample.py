import os
import shutil

SRC_DIR = r"V:\Projects\avoloka_project"
OUT_DIR = os.path.join(SRC_DIR, "data_sampled_98mb")

SMALL_FILES = [
    "campaign_desc.csv",
    "campaign_table.csv",
    "coupon_redempt.csv",
    "hh_demographic.csv"
]

LARGE_FILES = [
    "coupon.csv",
    "product.csv",
    "transaction_data.csv",
    "causal_data.csv"
]

def get_sizes(file_list):
    return {f: os.path.getsize(os.path.join(SRC_DIR, f)) for f in file_list}

def run_sampling(fraction):
    if os.path.exists(OUT_DIR):
        shutil.rmtree(OUT_DIR)
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1. Copy small files
    for sf in SMALL_FILES:
        src = os.path.join(SRC_DIR, sf)
        dst = os.path.join(OUT_DIR, sf)
        shutil.copy2(src, dst)
        print(f"Copied {sf}: {os.path.getsize(dst):,d} bytes")

    # 2. Sample large files
    for lf in LARGE_FILES:
        src = os.path.join(SRC_DIR, lf)
        dst = os.path.join(OUT_DIR, lf)
        print(f"Sampling {lf} with fraction {fraction:.6f}...")

        with open(src, "rb") as f_in, open(dst, "wb", buffering=4*1024*1024) as f_out:
            header = f_in.readline()
            f_out.write(header)

            acc = 0.5  # centered Bresenham accumulator
            line_count = 0
            kept_count = 0

            for line in f_in:
                line_count += 1
                acc += fraction
                if acc >= 1.0:
                    f_out.write(line)
                    acc -= 1.0
                    kept_count += 1

        dst_sz = os.path.getsize(dst)
        print(f"  -> {lf}: original {line_count:,d} lines, kept {kept_count:,d} lines, size = {dst_sz:,d} bytes")

    # Compute total size
    total_sz = sum(os.path.getsize(os.path.join(OUT_DIR, f)) for f in os.listdir(OUT_DIR))
    print(f"\n==========================================")
    print(f"Total folder size: {total_sz:,d} bytes")
    print(f"Decimal MB: {total_sz / 1_000_000:.3f} MB")
    print(f"Binary MiB: {total_sz / (1024*1024):.3f} MiB")
    print(f"Within 97-99 MB range? {97_000_000 <= total_sz <= 99_000_000}")
    print(f"==========================================")
    return total_sz

if __name__ == "__main__":
    small_sz = sum(os.path.getsize(os.path.join(SRC_DIR, f)) for f in SMALL_FILES)
    large_sz = sum(os.path.getsize(os.path.join(SRC_DIR, f)) for f in LARGE_FILES)
    target_bytes = 98_000_000
    target_large = target_bytes - small_sz
    f = target_large / large_sz
    print(f"Calculated fraction: {f:.8f}")
    run_sampling(f)
