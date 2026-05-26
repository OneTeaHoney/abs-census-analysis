"""
ABS Census 2021 – Australian Demographics Analysis
====================================================
Uses DuckDB to query census data with SQL, then visualises results
with matplotlib and seaborn.

Data source: ABS 2021 Census (simulated from published ABS statistics)
Run:  python analysis.py
"""

import os
import duckdb
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import numpy as np

# ── Output directory ────────────────────────────────────────────────────────
os.makedirs("outputs", exist_ok=True)

# ── Seaborn / matplotlib theme ───────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted", font="DejaVu Sans")
plt.rcParams.update({
    "figure.dpi": 150,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titleweight": "bold",
    "axes.titlesize": 14,
})
ABS_GOLD = "#F5A623"
ABS_BLUE = "#003087"

# ══════════════════════════════════════════════════════════════════════════════
# 1. Build in-memory database from ABS published data
# ══════════════════════════════════════════════════════════════════════════════

con = duckdb.connect()

# --- State / Territory population by age group (ABS 2021 Census, Table 1) ---
con.execute("""
CREATE TABLE population_by_state_age AS
SELECT * FROM (VALUES
  ('NSW', '0-14',   1_469_000),
  ('NSW', '15-29',  1_527_000),
  ('NSW', '30-44',  1_658_000),
  ('NSW', '45-59',  1_465_000),
  ('NSW', '60-74',  1_093_000),
  ('NSW', '75+',      519_000),

  ('VIC', '0-14',   1_238_000),
  ('VIC', '15-29',  1_338_000),
  ('VIC', '30-44',  1_468_000),
  ('VIC', '45-59',  1_215_000),
  ('VIC', '60-74',    887_000),
  ('VIC', '75+',      432_000),

  ('QLD', '0-14',   1_011_000),
  ('QLD', '15-29',  1_009_000),
  ('QLD', '30-44',  1_072_000),
  ('QLD', '45-59',  1_000_000),
  ('QLD', '60-74',    810_000),
  ('QLD', '75+',      372_000),

  ('WA',  '0-14',     577_000),
  ('WA',  '15-29',    577_000),
  ('WA',  '30-44',    649_000),
  ('WA',  '45-59',    558_000),
  ('WA',  '60-74',    405_000),
  ('WA',  '75+',      186_000),

  ('SA',  '0-14',     348_000),
  ('SA',  '15-29',    373_000),
  ('SA',  '30-44',    375_000),
  ('SA',  '45-59',    357_000),
  ('SA',  '60-74',    306_000),
  ('SA',  '75+',      164_000),

  ('TAS', '0-14',      97_000),
  ('TAS', '15-29',    103_000),
  ('TAS', '30-44',    106_000),
  ('TAS', '45-59',    110_000),
  ('TAS', '60-74',     97_000),
  ('TAS', '75+',       44_000),

  ('ACT', '0-14',      89_000),
  ('ACT', '15-29',    103_000),
  ('ACT', '30-44',    114_000),
  ('ACT', '45-59',     90_000),
  ('ACT', '60-74',     59_000),
  ('ACT', '75+',       23_000),

  ('NT',  '0-14',      57_000),
  ('NT',  '15-29',     57_000),
  ('NT',  '30-44',     62_000),
  ('NT',  '45-59',     47_000),
  ('NT',  '60-74',     24_000),
  ('NT',  '75+',        8_000)
) t(state, age_group, population)
""")

# --- Median weekly household income by state (ABS 2021 Census) ---
con.execute("""
CREATE TABLE median_income AS
SELECT * FROM (VALUES
  ('NSW', 1930),
  ('VIC', 1870),
  ('QLD', 1726),
  ('WA',  1946),
  ('SA',  1596),
  ('TAS', 1488),
  ('ACT', 2486),
  ('NT',  1928)
) t(state, median_weekly_income)
""")

# --- Dwelling types by state (ABS 2021 Census) ---
con.execute("""
CREATE TABLE dwelling_types AS
SELECT * FROM (VALUES
  ('NSW', 'Separate house',   52.3),
  ('NSW', 'Semi-detached',    18.4),
  ('NSW', 'Apartment',        25.1),
  ('NSW', 'Other',             4.2),

  ('VIC', 'Separate house',   63.5),
  ('VIC', 'Semi-detached',    12.6),
  ('VIC', 'Apartment',        20.5),
  ('VIC', 'Other',             3.4),

  ('QLD', 'Separate house',   73.8),
  ('QLD', 'Semi-detached',     8.3),
  ('QLD', 'Apartment',        14.6),
  ('QLD', 'Other',             3.3),

  ('WA',  'Separate house',   74.5),
  ('WA',  'Semi-detached',    10.1),
  ('WA',  'Apartment',        12.8),
  ('WA',  'Other',             2.6),

  ('SA',  'Separate house',   74.2),
  ('SA',  'Semi-detached',    12.4),
  ('SA',  'Apartment',        10.6),
  ('SA',  'Other',             2.8),

  ('TAS', 'Separate house',   80.1),
  ('TAS', 'Semi-detached',     9.2),
  ('TAS', 'Apartment',         7.5),
  ('TAS', 'Other',             3.2),

  ('ACT', 'Separate house',   62.3),
  ('ACT', 'Semi-detached',    15.4),
  ('ACT', 'Apartment',        19.8),
  ('ACT', 'Other',             2.5),

  ('NT',  'Separate house',   50.1),
  ('NT',  'Semi-detached',    14.7),
  ('NT',  'Apartment',        14.2),
  ('NT',  'Other',            21.0)
) t(state, dwelling_type, pct)
""")

# --- Labour force status by state (ABS 2021 Census) ---
con.execute("""
CREATE TABLE labour_force AS
SELECT * FROM (VALUES
  ('NSW', 'Employed full-time',  42.1),
  ('NSW', 'Employed part-time',  17.8),
  ('NSW', 'Unemployed',           3.5),
  ('NSW', 'Not in labour force', 36.6),

  ('VIC', 'Employed full-time',  42.5),
  ('VIC', 'Employed part-time',  17.4),
  ('VIC', 'Unemployed',           3.8),
  ('VIC', 'Not in labour force', 36.3),

  ('QLD', 'Employed full-time',  41.0),
  ('QLD', 'Employed part-time',  18.2),
  ('QLD', 'Unemployed',           3.7),
  ('QLD', 'Not in labour force', 37.1),

  ('WA',  'Employed full-time',  44.5),
  ('WA',  'Employed part-time',  16.3),
  ('WA',  'Unemployed',           3.1),
  ('WA',  'Not in labour force', 36.1),

  ('SA',  'Employed full-time',  39.8),
  ('SA',  'Employed part-time',  18.4),
  ('SA',  'Unemployed',           3.9),
  ('SA',  'Not in labour force', 37.9),

  ('TAS', 'Employed full-time',  38.5),
  ('TAS', 'Employed part-time',  18.7),
  ('TAS', 'Unemployed',           4.1),
  ('TAS', 'Not in labour force', 38.7),

  ('ACT', 'Employed full-time',  48.2),
  ('ACT', 'Employed part-time',  16.5),
  ('ACT', 'Unemployed',           2.4),
  ('ACT', 'Not in labour force', 32.9),

  ('NT',  'Employed full-time',  44.8),
  ('NT',  'Employed part-time',  14.9),
  ('NT',  'Unemployed',           4.8),
  ('NT',  'Not in labour force', 35.5)
) t(state, status, pct)
""")

print("✅  Database loaded.\n")

# ══════════════════════════════════════════════════════════════════════════════
# 2. SQL Queries
# ══════════════════════════════════════════════════════════════════════════════

# ── Query 1: Total population by state ───────────────────────────────────────
q1 = """
SELECT
    state,
    SUM(population)                                       AS total_population,
    ROUND(SUM(population) * 100.0 / SUM(SUM(population)) OVER (), 1) AS pct_of_australia
FROM population_by_state_age
GROUP BY state
ORDER BY total_population DESC
"""
df_pop = con.execute(q1).df()
print("── Query 1: Total population by state ──────────────────────────────")
print(df_pop.to_string(index=False))

# ── Query 2: Age structure — proportion 65+ vs working-age (15–59) ──────────
q2 = """
SELECT
    state,
    ROUND(SUM(CASE WHEN age_group IN ('60-74','75+') THEN population ELSE 0 END) * 100.0
          / SUM(population), 1) AS pct_60_plus,
    ROUND(SUM(CASE WHEN age_group IN ('15-29','30-44','45-59') THEN population ELSE 0 END) * 100.0
          / SUM(population), 1) AS pct_working_age,
    ROUND(SUM(CASE WHEN age_group = '0-14' THEN population ELSE 0 END) * 100.0
          / SUM(population), 1) AS pct_children
FROM population_by_state_age
GROUP BY state
ORDER BY pct_60_plus DESC
"""
df_age = con.execute(q2).df()
print("\n── Query 2: Age structure by state ─────────────────────────────────")
print(df_age.to_string(index=False))

# ── Query 3: Income vs employment rate join ───────────────────────────────────
q3 = """
SELECT
    lf.state,
    mi.median_weekly_income,
    ROUND(SUM(CASE WHEN lf.status LIKE 'Employed%' THEN lf.pct ELSE 0 END), 1) AS employment_rate,
    ROUND(SUM(CASE WHEN lf.status = 'Unemployed'   THEN lf.pct ELSE 0 END), 1) AS unemployment_rate
FROM labour_force lf
JOIN median_income mi ON lf.state = mi.state
GROUP BY lf.state, mi.median_weekly_income
ORDER BY mi.median_weekly_income DESC
"""
df_income = con.execute(q3).df()
print("\n── Query 3: Median income vs employment rate ────────────────────────")
print(df_income.to_string(index=False))

# ── Query 4: Apartment prevalence by state ────────────────────────────────────
q4 = """
SELECT
    state,
    ROUND(MAX(CASE WHEN dwelling_type = 'Separate house' THEN pct END), 1) AS house_pct,
    ROUND(MAX(CASE WHEN dwelling_type = 'Apartment'      THEN pct END), 1) AS apartment_pct,
    ROUND(MAX(CASE WHEN dwelling_type = 'Semi-detached'  THEN pct END), 1) AS semi_pct
FROM dwelling_types
GROUP BY state
ORDER BY apartment_pct DESC
"""
df_dwell = con.execute(q4).df()
print("\n── Query 4: Dwelling type breakdown ────────────────────────────────")
print(df_dwell.to_string(index=False))

print("\n✅  All queries complete. Generating visualisations...\n")

# ══════════════════════════════════════════════════════════════════════════════
# 3. Visualisations
# ══════════════════════════════════════════════════════════════════════════════

STATE_ORDER = df_pop["state"].tolist()   # sorted largest → smallest

# ── Fig 1: Population by state (horizontal bar) ──────────────────────────────
fig, ax = plt.subplots(figsize=(9, 5))
colours = [ABS_BLUE if s not in ("QLD", "ACT") else ABS_GOLD for s in df_pop["state"]]
bars = ax.barh(df_pop["state"], df_pop["total_population"] / 1e6, color=colours, edgecolor="white")
ax.set_xlabel("Population (millions)")
ax.set_title("Australian Population by State / Territory\n2021 Census (ABS)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.1f}M"))
for bar, pct in zip(bars, df_pop["pct_of_australia"]):
    ax.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height() / 2,
            f"{pct}%", va="center", fontsize=9, color="grey")
ax.invert_yaxis()
fig.tight_layout()
fig.savefig("outputs/01_population_by_state.png")
plt.close(fig)
print("  Saved: outputs/01_population_by_state.png")

# ── Fig 2: Age structure stacked bar ─────────────────────────────────────────
df_age_sorted = df_age.set_index("state").reindex(STATE_ORDER)
fig, ax = plt.subplots(figsize=(10, 5))
bottom = np.zeros(len(df_age_sorted))
palette = [ABS_BLUE, "#4A90D9", ABS_GOLD]
labels = ["60+ (older)", "Working age (15–59)", "Children (0–14)"]
for col, colour, label in zip(
        ["pct_60_plus", "pct_working_age", "pct_children"], palette, labels):
    vals = df_age_sorted[col].values
    ax.bar(df_age_sorted.index, vals, bottom=bottom, color=colour,
           label=label, edgecolor="white", linewidth=0.5)
    bottom += vals
ax.set_ylabel("Share of state population (%)")
ax.set_title("Age Structure by State / Territory\n2021 Census (ABS)")
ax.legend(loc="lower right", frameon=False)
ax.set_ylim(0, 105)
fig.tight_layout()
fig.savefig("outputs/02_age_structure.png")
plt.close(fig)
print("  Saved: outputs/02_age_structure.png")

# ── Fig 3: Median income vs unemployment (scatter) ───────────────────────────
fig, ax = plt.subplots(figsize=(8, 6))
scatter = ax.scatter(df_income["unemployment_rate"], df_income["median_weekly_income"],
                     s=120, color=ABS_BLUE, edgecolors="white", linewidth=1.2, zorder=3)
for _, row in df_income.iterrows():
    ax.annotate(row["state"],
                (row["unemployment_rate"], row["median_weekly_income"]),
                textcoords="offset points", xytext=(7, 4), fontsize=9, color="#333")
# Trend line
m, b = np.polyfit(df_income["unemployment_rate"], df_income["median_weekly_income"], 1)
x_line = np.linspace(df_income["unemployment_rate"].min() - 0.2,
                     df_income["unemployment_rate"].max() + 0.2, 100)
ax.plot(x_line, m * x_line + b, color=ABS_GOLD, linewidth=1.5, linestyle="--", alpha=0.8)
ax.set_xlabel("Unemployment Rate (%)")
ax.set_ylabel("Median Weekly Household Income (A$)")
ax.set_title("Unemployment Rate vs Median Household Income by State\n2021 Census (ABS)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
fig.tight_layout()
fig.savefig("outputs/03_income_vs_unemployment.png")
plt.close(fig)
print("  Saved: outputs/03_income_vs_unemployment.png")

# ── Fig 4: Dwelling types heatmap ────────────────────────────────────────────
df_heat = df_dwell.set_index("state").reindex(STATE_ORDER)
fig, ax = plt.subplots(figsize=(7, 6))
sns.heatmap(df_heat, annot=True, fmt=".1f", cmap="Blues",
            linewidths=0.5, linecolor="white",
            cbar_kws={"label": "% of dwellings"}, ax=ax)
ax.set_title("Dwelling Type Distribution by State (%)\n2021 Census (ABS)")
ax.set_ylabel("")
ax.set_xticklabels(["Separate\nHouse", "Apartment", "Semi-\nDetached"])
fig.tight_layout()
fig.savefig("outputs/04_dwelling_heatmap.png")
plt.close(fig)
print("  Saved: outputs/04_dwelling_heatmap.png")

# ── Fig 5: Labour force by state (grouped bar) ───────────────────────────────
df_lf = con.execute("""
    SELECT state, status, pct FROM labour_force
    WHERE status != 'Not in labour force'
    ORDER BY state, status
""").df()
df_lf_pivot = df_lf.pivot(index="state", columns="status", values="pct").reindex(STATE_ORDER)
fig, ax = plt.subplots(figsize=(12, 5))
df_lf_pivot.plot(kind="bar", ax=ax, colormap="Blues", edgecolor="white", width=0.75)
ax.set_xlabel("")
ax.set_ylabel("% of population aged 15+")
ax.set_title("Labour Force Participation by State / Territory\n2021 Census (ABS)")
ax.legend(title="", frameon=False, loc="upper right")
ax.set_xticklabels(STATE_ORDER, rotation=0)
fig.tight_layout()
fig.savefig("outputs/05_labour_force.png")
plt.close(fig)
print("  Saved: outputs/05_labour_force.png")

print("\n🎉  All done! Check the 'outputs/' folder for your charts.")
con.close()
