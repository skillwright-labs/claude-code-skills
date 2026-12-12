---
name: data-visualization
description: Choose and build clear, honest charts and dashboards with Python (matplotlib, seaborn, plotly), JavaScript (D3, Chart.js, Vega-Lite), Excel/Sheets, Tableau or Power BI, covering picking the right chart for the question, colour and accessibility, labeling and annotation, avoiding misleading visuals, small multiples, maps, and dashboard layout. Use when someone needs a chart or dashboard made, wants to improve a visualization, or asks which chart to use.
---

# Data Visualization

## 1. Start with the question

What should the viewer learn or decide? Who's the audience (executives scanning, analysts exploring, the public)? What's the medium (slide, report, interactive dashboard, social)? Write the takeaway as a sentence first; the chart should make that sentence obvious.

## 2. Choose the chart

| Question | Good choices | Avoid |
|---|---|---|
| Change over time | Line; column for few periods | Pie, area stacks with many series |
| Compare categories | Horizontal bar (sorted), dot plot | 3D bars, radar for many items |
| Part-to-whole | Stacked bar (few parts), 100% bar, treemap; pie only for 2–4 parts | Donut with 8 slices |
| Distribution | Histogram, box/violin, strip/beeswarm | Bar of means only |
| Relationship | Scatter (+ trend line), bubble sparingly | Dual-axis lines that imply correlation |
| Ranking | Sorted bar, slope chart (two points in time) | Unsorted bars |
| Geography | Choropleth (normalized rates), symbol map for counts | Choropleth of raw counts |
| Many series | Small multiples with shared axes | Spaghetti line chart |

## 3. Honest by default

- Bar charts start at zero; line charts may zoom but label the axis clearly.
- Normalize when comparing groups of different size (per capita, rates, percentages).
- Same scale across panels you compare; avoid dual axes unless clearly labeled and necessary.
- Show uncertainty where it matters (confidence intervals, ranges); state sample size and data source and date.
- Don't cherry-pick time windows; note gaps, definition changes and outliers.

## 4. Design for reading

- Title states the takeaway ("Support tickets fell 30% after the redesign"); subtitle gives the metric, units and period.
- Label lines and bars directly instead of using a legend when possible; remove chart junk (heavy gridlines, borders, shadows); format numbers (1.2M, 45%).
- Colour: one highlight colour for the point, grey for context; sequential palettes for ordered values, diverging for above/below a midpoint, categorical with ≤ ~7 distinct hues. Use colour-blind-safe palettes (e.g. viridis for sequential, Okabe-Ito for up to 8 categories) and don't rely on colour alone. Contrast enough for text and marks.
- Annotate key events directly on the chart.

## 5. Implementation snippets

```python
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("tickets.csv", parse_dates=["month"])  # x must be real dates, not strings
redesign_date = pd.Timestamp("2026-03-01")
value = df.loc[df["month"] == redesign_date, "tickets"].iloc[0]

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(df["month"], df["tickets"], color="#1f77b4", linewidth=2)
ax.set_title("Support tickets fell 30% after the March redesign", loc="left", fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
ax.set_ylim(bottom=0)
ax.annotate("Redesign launched", xy=(redesign_date, value), xytext=(10, 20), textcoords="offset points", arrowprops={"arrowstyle": "-"})
fig.tight_layout(); fig.savefig("tickets.png", dpi=200)
```
Plotly for interactive HTML (`fig.write_html`), seaborn for statistical plots, Vega-Lite/Altair for declarative grammar-of-graphics, D3 for fully custom web graphics, Chart.js for simple web charts.

## 6. Dashboards

Top-left: the most important KPI with comparison (vs. target or previous period). Group related charts; consistent scales, colours and time windows; filters that apply clearly; fewer, focused views over one crowded page; define every metric (tooltip or glossary); check load time and mobile layout. In BI tools (Tableau, Power BI, Looker Studio), build on a clean, documented data model.

## Output

The recommended chart type with a reason, the chart code or tool steps, the takeaway title, and notes on data caveats. For reviews: specific fixes ranked by impact on clarity and honesty.
