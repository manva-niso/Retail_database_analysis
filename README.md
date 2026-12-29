# Avaloka — Retail Margin & Dunnhumby Analytics

**Avaloka Retail Analytics** is an end-to-end empirical grocery margin, promotion, and customer-intelligence study built with **Python 3.12**, **Jupyter Notebook**, **PostgreSQL**, **Chart.js**, **Tailwind CSS**, and **GitHub Pages**.

- **Interactive Analytics Dashboard (GitHub Pages):** [https://manva-niso.github.io/Retail_database_analysis/](https://manva-niso.github.io/Retail_database_analysis/)
- **Detailed Study Write-up:** [`docs/README.md`](docs/README.md)

## Architecture Highlights

- **102-Week Empirical Dataset**: Analyzes **299,787 transactions**, **158,567 baskets**, **2,498 households**, and **40,502 SKUs** from the Dunnhumby Complete Journey dataset (`$928,388.19` net sales, `15.18%` effective promo rate, `2,318` coupon redemptions).
- **Private-Label vs. National-Brand Margin Analysis**: Segments department revenue, retail discounts, and coupon redemptions to quantify margin-expansion opportunities across staple categories.
- **Demographic & Store Profiling**: Slices household spend by income tier, age group, and household type, alongside top-store promo intensity and market-basket lift pairs.
- **Zero-Backend GitHub Pages Dashboard**: Pre-aggregated `docs/data/summary.json` (~26 KB) powers an instant-loading interactive dashboard with week-window and brand-focus filters.

## Project Structure

```text
.
├── .github/workflows/
│   └── pages.yml                                 # GitHub Pages deployment workflow
├── analysis_pipeline/
│   ├── Retail_Margin_Analysis_Pipeline.ipynb     # End-to-end analysis notebook
│   └── charts/                                   # 25 exported diagnostic PNG charts
├── docs/
│   ├── data/summary.json                         # Pre-aggregated dashboard metrics
│   ├── index.html                                # Interactive Chart.js dashboard
│   └── README.md                                 # Full research report & findings
└── Report.docx                                   # Formatted analysis report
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

## Entrypoints & Outputs

This is an analytics pipeline and static BI dashboard rather than an HTTP API service:

- **Dashboard UI:** `docs/index.html` (deployed via `.github/workflows/pages.yml`)
- **Aggregated Metrics Feed:** `docs/data/summary.json`
- **Pipeline Notebook:** `analysis_pipeline/Retail_Margin_Analysis_Pipeline.ipynb`
