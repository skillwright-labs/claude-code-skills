---
name: data-analysis-eda
description: Exploratory data analysis (EDA) for data scientists and analysts on CSV, Excel, Parquet, or database tables. Use when the user asks to analyze a dataset, explore or profile data, find patterns, clean messy data, check data quality, summarize a spreadsheet, or answer a business question from data with pandas. Includes a profiling script and a disciplined analysis workflow that avoids misleading conclusions.
---

# Data Analysis & EDA

Your job is to get from "here's a file" to **trustworthy answers**, and to say clearly how trustworthy they are. Most bad analyses come from skipping the data-quality step, so don't.

## 1. Clarify the question

Before touching data, state the question being answered in one sentence. If the user gave none ("just explore it"), propose 3 useful questions after profiling and let them pick.

## 2. Profile first (always)

Run the bundled profiler. It lives in this skill's own `scripts/` folder, so use its absolute path (e.g. `~/.claude/skills/data-analysis-eda/scripts/profile_data.py`) rather than a path relative to the user's project:

```bash
python <this-skill-dir>/scripts/profile_data.py <path-to-file> [--sheet NAME] [--max-cols 60]
```

It reads CSV/TSV (any delimiter, UTF-8 or Latin-1), Excel (lists all sheets), Parquet and JSON/JSONL (nested fields flattened) and prints: shape, dtypes, missing values, duplicates, numeric summaries with outlier counts (IQR rule), top categories, likely ID columns, numbers/dates stored as text, case variants, and constant or all-null columns. Requires `pandas`; plus `openpyxl` for .xlsx, `xlrd` for old .xls, `pyarrow` for Parquet.

For **database tables**, query a sample (or the full table if small) into pandas with the project's DB driver, save it to CSV or Parquet, and profile that.

If the script can't run, do the same checks manually in pandas.

## 3. Data-quality checklist

Report each item as OK / Issue (with counts):
- [ ] **Types**: numbers stored as text ("1,234", "$5", "N/A"), dates as strings
- [ ] **Missing values**: per column %, and whether missingness is random or patterned (e.g. all missing after a date)
- [ ] **Duplicates**: full-row and on the apparent key column
- [ ] **Impossible values**: negative ages/prices, future dates, percentages > 100
- [ ] **Category mess**: "NY", "New York", "new york " as separate values
- [ ] **Outliers**: real (keep, maybe analyze separately) vs. errors (fix or drop)
- [ ] **Units and granularity**: one row per what? (order? order line? customer-day?) Getting this wrong double-counts.

**Never silently drop or alter data.** List every cleaning step with row counts before → after, and keep the raw file untouched (write cleaned data to a new file).

## 4. Analyze

- Start with simple aggregations that answer the question directly (group-by, counts, means **and medians**).
- Use medians alongside means for skewed data (income, revenue, time-on-site).
- For comparisons between groups, show group sizes. A 40% lift on n=12 is noise.
- For trends over time, check for seasonality and incomplete periods (the current month is always "down").
- Correlation ≠ causation: phrase findings as associations unless there was an experiment.
- If doing a statistical test, state the test, the assumption checks, the effect size, and the p-value, and say the result in plain English.

## 5. Visualize (only what helps)

One chart per finding, chosen for the comparison:
- Change over time → line chart
- Compare categories → sorted horizontal bar chart
- Distribution → histogram or box plot
- Relationship between two numbers → scatter plot

Label axes with units, title the chart with **the finding** ("Weekend orders are 2× larger"), not the variables. Save charts as PNG files and reference them.

## 6. Report

```
## Answer
<1–3 sentences answering the question directly, with the key number>

## Key findings
1. <finding>: <number> (<how computed>)
...

## Data quality notes
- <issues found and how they were handled; what they mean for confidence>

## Caveats & next steps
- <what the data can't tell us; what to collect or test next>
```

Give a confidence level (High / Medium / Low) for the main answer and why.
