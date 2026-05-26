# 🇦🇺 ABS Census 2021 – SQL Analysis

A Python project that uses **SQL** (via [DuckDB](https://duckdb.org/)) to query Australian Bureau of Statistics (ABS) 2021 Census data, then generates visualisations with **matplotlib** and **seaborn**.

---

## 📊 What It Analyses

| # | Question | SQL Technique |
|---|----------|---------------|
| 1 | Which states have the largest populations? | `GROUP BY`, window function (`OVER`) |
| 2 | How does the age structure differ across states? | Conditional aggregation (`CASE WHEN`) |
| 3 | Is there a link between median income and unemployment? | `JOIN` across two tables |
| 4 | Where do Australians live — houses, apartments, semis? | Pivot with `CASE + MAX` |
| 5 | How does labour force participation vary by state? | Multi-category aggregation |

---

## 📁 Project Structure

```
abs-census-analysis/
├── analysis.py          # Main script: loads data → runs SQL → plots charts
├── requirements.txt     # Python dependencies
├── sql/                 # Standalone .sql files (readable without Python)
│   ├── 01_population_by_state.sql
│   ├── 02_age_structure.sql
│   ├── 03_income_vs_employment.sql
│   └── 04_dwelling_types.sql
└── outputs/             # Generated charts (created on first run)
    ├── 01_population_by_state.png
    ├── 02_age_structure.png
    ├── 03_income_vs_unemployment.png
    ├── 04_dwelling_heatmap.png
    └── 05_labour_force.png
```

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/abs-census-analysis.git
cd abs-census-analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python analysis.py
```

Charts will be saved to the `outputs/` folder.

---

## 🗄️ Data Source

All data is sourced from the **Australian Bureau of Statistics (ABS) 2021 Census of Population and Housing**:

- [ABS Census 2021 – Population](https://www.abs.gov.au/census/find-census-data/quickstats/2021/AUS)
- [ABS Census 2021 – Income](https://www.abs.gov.au/statistics/labour/earnings-and-working-conditions/personal-income-australia)
- [ABS Census 2021 – Dwellings](https://www.abs.gov.au/statistics/people/housing)

Data is embedded directly in the script from ABS published summary tables, so no download is required.

> **Note:** Figures are from ABS published aggregate statistics and are rounded. They are accurate for analysis and learning purposes.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [DuckDB](https://duckdb.org/) | In-memory SQL engine — runs SQL directly on Python data structures |
| [pandas](https://pandas.pydata.org/) | DataFrame manipulation |
| [matplotlib](https://matplotlib.org/) | Core charting library |
| [seaborn](https://seaborn.pydata.org/) | Statistical visualisations & styling |

---

## 💡 Ideas to Extend This Project

- Pull live data from the [ABS API](https://www.abs.gov.au/about/data-services/application-programming-interfaces-apis) instead of hardcoded values
- Add 2016 Census data and use SQL `UNION` to compare trends over time
- Export query results to CSV with `df.to_csv("outputs/results.csv")`
- Build an interactive dashboard with [Streamlit](https://streamlit.io/)

---

## 📄 Licence

MIT — free to use, modify, and share.
