# Dataset Setup (Dunnhumby Complete Journey)

The raw Dunnhumby CSV files are excluded from Git due to size and licensing.

1. Download **The Complete Journey** dataset from [Dunnhumby Source Files](https://www.dunnhumby.com/source-files/).
2. Place the extracted CSVs under `Entire_dataset/` (`transaction_data.csv`, `product.csv`, `hh_demographic.csv`, `campaign_desc.csv`, `campaign_table.csv`, `coupon_redempt.csv`).
3. To reproduce the consistent **299,787-row** sample analyzed in the notebook and GitHub Pages dashboard, place the joined sample at:
   `misk remade datasets/Retail_Master_Data.csv` (299,787 rows × 23 columns, 102 weeks, `$928,388.19` net sales).
4. Install dependencies and run the single canonical notebook:
   ```bash
   pip install -r requirements.txt
   jupyter notebook Retail_Margin_Analysis_Pipeline.ipynb
   ```
