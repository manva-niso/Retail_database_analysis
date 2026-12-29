# Avaloka — Retail Margin & Dunnhumby Analytics

**Avaloka Retail Analytics** is an end-to-end empirical grocery margin, promotion, and customer-intelligence study built with **Python 3.12**, **Pandas**, **NumPy**, **Matplotlib**, **Jupyter Notebook**, **Chart.js**, **Tailwind CSS**, and **GitHub Pages**.

- **Interactive Analytics Dashboard (GitHub Pages):** [https://manva-niso.github.io/Retail_database_analysis/](https://manva-niso.github.io/Retail_database_analysis/)
- **Main Analysis Report (PDF):** [`Report.pdf`](Report.pdf)
- **Detailed Study Write-up:** [`docs/README.md`](docs/README.md)
- **Dataset Source:** [Dunnhumby Complete Journey](https://www.dunnhumby.com/source-files/)

## Key Findings

1. **Department Foot Traffic Concentration:** Top 3 departments drive **84.3%** of transactions (Grocery: `63.6%`, Drug GM: `10.8%`, Produce: `9.9%`).
2. **Private-Label Opportunity Gap:** National Brands command `71.3%` of volume (`72.2%` of revenue) vs. Private Label at `28.7%`, highlighting margin-expansion runway in staple categories.
3. **Household Lifecycle Dynamics:** Mature two-adult households drive over `57.8%` of volume and spend over `$85,000` on private labels.
4. **Income-Driven Brand Elasticity:** Lower/middle-income tiers (`$15k–$75k`) show ~`30%` private-label share, dropping to `15.4%–16.6%` above `$175k`.

## Architecture Highlights

- **102-Week Empirical Dataset**: Analyzes the consistent **299,787-row** stratified sample (`Retail_Master_Data.csv`, **158,567 baskets**, **2,498 households**, and **40,502 SKUs**; `$928,388.19` net sales, `$1,094,589.06` gross shelf value, `15.18%` effective promo rate, `$868.27` manufacturer-funded match disc, `2,318` coupon redemptions, `898` unmatched product rows) across notebook, dashboard, and docs.
- **Data Quality & Elasticity**: Excludes non-unit `KIOSK-GAS` / `MISC SALES TRAN` quantities from `avg_units_per_line` (`1.25–1.51` across all 6 buckets). Within-SKU fixed-effects price elasticity is negative across all 10 top departments (`MEAT-PCKGD` `-0.858`, `GROCERY` `-0.492`, `DELI` `-0.013`). All basket-lift (`39.4%` multi-category; top pair `Hispanic + Vegetables - Shelf Stable` `2.19x`) and `extra_units` (`+1.6%` to `+25.3%`) figures are computed directly from the sample and framed as **observational associations, not causal proof**.
- **Zero-Backend GitHub Pages Dashboard**: Pre-aggregated `docs/data/summary.json` powers a 3-tab Chart.js dashboard (`Executive Summary`, `Promo & Discount Lift`, `Customers & Stores`).

> **Known limitations / backlog:** Remove duplicate notebook (`analysis_pipeline/Retail_Margin_Analysis_Pipeline.ipynb`), add `requirements.txt` / `pyproject.toml`, and document Dunnhumby download steps; Dunnhumby omits COGS so promo/elasticity metrics are revenue/unit proxies.

## Data & Flow Diagrams

### Data Schema (Dunnhumby Entities)

```mermaid
erDiagram
  HOUSEHOLD ||--o{ TRANSACTION : places
  PRODUCT ||--o{ TRANSACTION : sold_in
  HOUSEHOLD ||--o{ CAMPAIGN_TARGET : receives
  CAMPAIGN ||--o{ CAMPAIGN_TARGET : targets
  CAMPAIGN ||--o{ COUPON_REDEMPTION : redeems
  HOUSEHOLD ||--o{ COUPON_REDEMPTION : uses
  TRANSACTION {
    int household_key
    bigint BASKET_ID
    int PRODUCT_ID
    int WEEK_NO
    float SALES_VALUE
    float RETAIL_DISC
    float COUPON_DISC
  }
  PRODUCT {
    int PRODUCT_ID
    string DEPARTMENT
    string BRAND
    string COMMODITY_DESC
  }
  HOUSEHOLD {
    int household_key
    string INCOME_DESC
    string AGE_DESC
    string HOUSEHOLD_SIZE_DESC
  }
```

### Analytics & Publishing Flow

```mermaid
flowchart LR
  Raw["Dunnhumby CSV/JSON\n(data_json/)"] --> NB["Retail_Margin_Analysis_Pipeline.ipynb"]
  Raw --> Agg["Aggregation Script\n(sampled subset)"]
  Agg --> JSON["docs/data/summary.json\n(~26 KB)"]
  JSON --> UI["docs/index.html\n(Chart.js + Tailwind)"]
  UI --> GHA[".github/workflows/pages.yml"]
  GHA --> Pages["GitHub Pages"]
```

## Project Structure

```text
.
├── .github/workflows/pages.yml                   # GitHub Pages deployment workflow
├── analysis_pipeline/
│   └── Retail_Margin_Analysis_Pipeline.ipynb     # End-to-end analysis notebook
├── docs/
│   ├── data/summary.json                         # Pre-aggregated dashboard metrics
│   ├── index.html                                # Interactive Chart.js dashboard
│   └── README.md                                 # Full research report & findings
└── LICENSE
```

## Quick Start

### View the Live Dashboard

Open [https://manva-niso.github.io/Retail_database_analysis/](https://manva-niso.github.io/Retail_database_analysis/) or serve locally:

```bash
python -m http.server 8080 --directory docs
```

Then visit `http://localhost:8080`.

### Run the Analysis Notebook

```bash
jupyter notebook analysis_pipeline/Retail_Margin_Analysis_Pipeline.ipynb
```

## Known Limitations

- Dunnhumby Complete Journey omits true COGS, so the dashboard reports realized revenue and promotional discount rates rather than true accounting gross margin.
- Static GitHub Pages snapshot — no live POS streaming backend.

## License

MIT License. See [LICENSE](LICENSE).
