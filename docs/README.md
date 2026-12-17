# Retail Margin Optimization & Customer Intelligence Analysis
### *An Empirical Data Science Study of 102 Weeks of Retail Transactions using Avaloka AI*

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18.7-336791.svg)](https://www.postgresql.org/)
[![Platform](https://img.shields.io/badge/AI_Platform-Avaloka.ai-darkgreen.svg)](https://avaloka.ai)
[![Dataset](https://img.shields.io/badge/Dataset-Dunnhumby_Complete_Journey-orange.svg)](https://www.dunnhumby.com/source-files/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Interactive Analytics Dashboard (GitHub Pages):** **[https://manva-niso.github.io/Retail_database_analysis/](https://manva-niso.github.io/Retail_database_analysis/)** — 102-week sales &amp; discount trajectories, brand splits, campaign redemptions, and household demographics.

---

## 📌 Executive Summary

Modern grocery retailers operate on razor-thin profit margins (1.5% to 3.0%). While **Store Private Label products** offer significantly higher gross margins (**30%–45%**) compared to **National Brands** (**15%–20%**), supermarket management frequently mismanages this trade-off through indiscriminate discounting and poor category placement.

This project delivers an end-to-end empirical investigation of **299,787 customer transactions** across 102 weeks using **Avaloka AI** (https://avaloka.ai) combined with custom Python data pipelines and a cloud-native PostgreSQL analytical warehouse.

### Key Discoveries:
1. **Department Foot Traffic Pareto Concentration:** Out of 37 departments, the top 3 account for **84.3%** of all transactions (Grocery: 63.6%, Drug GM: 10.8%, Produce: 9.9%).
2. **The Private-Label Opportunity Gap:** National Brands command **71.3%** of volume and **72.2%** of dollar revenue. Store private label holds only **28.7%** volume share, revealing an under-penetrated margin expansion runway in staple categories.
3. **Household Lifecycle Dynamics:** Mature two-adult households (with and without children) drive **over 57.8% of volume** and spend **over $85,000 on private labels**.
4. **Income-Driven Brand Elasticity:** Lower and middle-income tiers ($15k–$75k) exhibit strong private-label elasticity (~30% share). Above $175k, private label share plummets to **15.4%–16.6%**, proving that affluent shoppers insist on national brands regardless of promotional discounts.

---

## 🏗️ Technical Architecture & Pipeline

```
                                  [ Raw Dunnhumby Dataset ]
                                     8 CSVs · 847.05 MB
                                             │
                                             ▼
                          [ Stratified Systematic Downsampling ]
                                  (Bresenham Stride Engine)
                                             │
                                             ▼
                             [ Sampled Dataset: 98.00 MB ]
                                  98,001,464 bytes
                                             │
                    ┌────────────────────────┴────────────────────────┐
                    ▼                                                 ▼
        [ Cloud PostgreSQL 18 ]                            [ Master Denormalizer ]
         Neon Serverless DB                                 299,787 rows × 23 cols
         Streaming COPY Ingestion                                     │
         B-Tree Indexing (7 Keys)                     ┌───────────────┴───────────────┐
                    │                                 ▼                               ▼
                    ▼                     [ Retail_Master_Data.csv ]     [ Excel Multi-Sheet ]
        [ Public SQL Endpoints ]                 (41.03 MB)                  (53.90 MB)
                                                      │
                                                      ▼
                                            [ Avaloka AI Platform ]
                                           (https://avaloka.ai)
                                           Data Readiness: 71/100
                                           6 Auto-Insights & Charts
                                           Multi-Agent Audit & Chat
```

---

## 📊 Analytical Findings Summary

### 1. Department Breakdown (Top 5)
| Department | Transactions | Share (%) | Total Sales Value ($) | Dominant Brand Mix |
| :--- | :---: | :---: | :---: | :---: |
| **GROCERY** | 189,996 | 63.6% | $471,615.64 | National 73.0% / Private 27.0% |
| **DRUG GM** | 32,182 | 10.8% | $122,449.50 | National 86.8% / Private 13.2% |
| **PRODUCE** | 29,714 | 9.9% | $64,476.58 | National 70.2% / Private 29.8% |
| **MEAT** | 10,150 | 3.4% | $62,620.22 | National 89.2% / Private 10.8% |
| **KIOSK-GAS** | 2,541 | 0.8% | $62,549.71 | Fuel & Convenience Staples |

### 2. Private Label vs. National Share by Household Income Tier
| Household Income Tier | National Brand Spend | Private Label Spend | Private Label Share (%) | Behavioral Archetype |
| :--- | :---: | :---: | :---: | :--- |
| **$100K–$124K** | $15,597.27 | $7,526.61 | **32.55%** | Smart Shoppers / Premium Value |
| **$15K–$24K** | $24,316.11 | $10,751.46 | **30.66%** | Budget Constrained |
| **Under $15K** | $27,037.62 | $11,521.56 | **29.88%** | Value Maximizers |
| **$35K–$49K** | $67,832.41 | $28,029.51 | **29.24%** | Core Middle-Class Mainstream |
| **$50K–$74K** | $91,186.68 | $34,259.07 | **27.31%** | Core Mainstream Backbone |
| **$175K–$199K** | $8,750.53 | $2,431.52 | **21.74%** | Brand Loyalists |
| **$250K+** | $11,318.51 | $2,252.97 | **16.60%** | Inelastic Brand Insisters |

---

## 🔍 Critical Platform Evaluation: Avaloka AI

As part of the assignment, Avaloka AI was audited across ingestion, feature selection, validation, and dashboarding:

### 🟢 Platform Strengths:
* **Instant Automated Domain Recognition:** Automatically categorized the raw CSV as `Retail / Market Basket Analysis` with 299,787 rows.
* **Rapid Readiness Profiling:** Generated a Data Readiness Score (**71/100**) and detected distribution skewness (quantity right-skew of 14.74).
* **Automated Visual Dashboards:** Generated interactive horizontal bar charts, log-scale scatter plots, and donut charts without manual code.

### 🔴 Failure Modes & Architectural Limitations:
* **Validation Layer Schema Mismatch:** Complex, multi-part questions caused internal validation errors (`the plan promised a column 'INCOME_DESC'; result has ['DEPARTMENT', 'household_key']`). Required decomposing questions into single-grouping prompts.
* **Column Ambiguity:** Lacked autonomous domain disambiguation between `household_key` (shopper ID) and `HOUSEHOLD_SIZE_DESC` (family size).
* **Missing Value Presentation:** Automatically plotted un-surveyed demographic nulls as a massive "Unknown" ($411k) bar without prompting to isolate surveyed cohorts.

---

## 🎬 2-Minute Screen Recording Screenplay

| Timestamp | Visual Screen Target | Spoken Voiceover Narration |
| :--- | :--- | :--- |
| **0:00 – 0:25** | **Avaloka Overview** (299k rows, 23 cols, 71 score) | *"Hello! For this analysis, I evaluated Dunnhumby's 2-year grocery retail dataset using Avaloka AI. Avaloka ingested nearly 300,000 transactions across 23 dimensions, automatically classifying the workload as Market Basket Analysis with a 71 readiness score."* |
| **0:25 – 0:55** | **Auto-Insights** (Department 63.6%, Brand 71.3% vs 28.7%) | *"The central commercial problem is grocery margin erosion. While Grocery dominates foot traffic at 63.6%, store private label represents only 28.7% of volume. Because private labels yield 30-45% margins compared to 15-20% for national brands, expanding store brand penetration is the primary profit lever."* |
| **0:55 – 1:25** | **Demographics & Income** (Donut chart & Income Sales bars) | *"On customer demographics, Avaloka identified that mature 2-adult households generate over 57% of volume. Furthermore, cross-tabulating income tiers demonstrates that middle-income shoppers ($35k-$75k) have high private-label adoption (~30%), while affluent shoppers above $175k insist on national brands."* |
| **1:25 – 2:00** | **Critique & Wrap-up** (Key Findings drawer & Chat) | *"Critically evaluating Avaloka: its automated statistical profiling and auto-charts saved substantial time. However, its strict validation layer required us to decompose multi-part prompts to avoid schema errors. Ultimately, it provided rigorous data evidence to inform retail pricing strategy. Thank you!"* |

---

## 📁 Repository Structure

```text
├── README.md                                          # Complete technical documentation & executive report
├── .gitignore                                         # Git ignore rules for datasets & caches
├── Retail_Margin_Analysis_Report_Final_BW.docx        # Final Black-and-White Word Report (with embedded SS)
├── sql/
│   └── schema.sql                                     # PostgreSQL 18 DDL schemas & performance B-Tree indexes
├── src/
│   ├── downsample.py                                  # Bresenham systematic downsampling algorithm (847MB -> 98MB)
│   ├── load_postgres.py                               # High-throughput streaming COPY database loader
│   ├── clean_master.py                                # Data enrichment & zero-null imputation pipeline
│   ├── build_excel_datasets.py                        # Multi-sheet Excel & master denormalizer
│   ├── create_json.py                                 # Streaming JSON serializer
│   └── build_final_bw_report.py                       # Automated python-docx monochrome report compiler
└── Avaloka ss/                                        # 14 High-resolution Avaloka AI dashboard screenshots
```

---

## 🚀 How to Reproduce

1. **Downsample the dataset to 98 MB:**
   ```bash
   python src/downsample.py
   ```
2. **Stream into PostgreSQL Database:**
   ```bash
   python src/load_postgres.py
   ```
3. **Generate Master Enriched Dataset & Excel files:**
   ```bash
   python src/build_excel_datasets.py
   ```
4. **Compile the Black-and-White Word Report:**
   ```bash
   python src/build_final_bw_report.py
   ```
