---
name: tableau-dashboards
description: Build clear, fast Tableau workbooks and dashboards, covering data sources (live vs. extract, relationships vs. joins, data model layers), dimensions and measures, discrete vs. continuous fields, calculated fields, table calculations (running totals, percent of total, rank, compute using / addressing and partitioning), LOD expressions (FIXED, INCLUDE, EXCLUDE) and the order of operations, filters (extract, data source, context, dimension, measure, table calc), parameters and parameter actions, dashboard actions, chart choice, dashboard layout and design, performance (Performance Recorder, extracts, filter design), publishing to Tableau Cloud/Server, row-level security, and common errors. Use when someone builds or fixes a Tableau viz, writes a calculated field or LOD, gets wrong totals or filters behaving unexpectedly, or needs a faster dashboard.
---

# Tableau Dashboards

## 1. Context

Tableau product and version (Desktop, Cloud, Server, Public: Public workbooks are visible to anyone), data source and size, live or extract, the question the dashboard should answer and for whom, the current fields and calculations, and what looks wrong (expected vs. actual numbers, screenshot of the view's shelves).

## 2. Data model

Use **relationships** (the logical layer, "noodles") by default: they keep each table at its native level of detail and avoid duplicating measures that joins cause. Use joins in the physical layer only when needed. Extracts (.hyper) for speed and offline use; live connections for real-time needs and very large governed databases. Keep only needed columns; hide unused fields; aggregate extracts when detail isn't needed.

## 3. Fields basics

Dimensions (categorize) vs. measures (aggregate); discrete (blue, headers) vs. continuous (green, axes). Many "weird chart" problems are a field with the wrong role or a date that's discrete when it should be continuous (or vice versa).

## 4. Calculations

```
// Row-level
Profit Ratio (row) = [Profit] / [Sales]

// Aggregate (usually what you want for ratios)
Profit Ratio = SUM([Profit]) / SUM([Sales])

// Conditional
Size Band = IF SUM([Sales]) >= 100000 THEN "Large" ELSEIF SUM([Sales]) >= 20000 THEN "Mid" ELSE "Small" END

// LOD: each customer's first order date
First Order = { FIXED [Customer ID] : MIN([Order Date]) }

// LOD: average sales per customer by region
Avg Sales per Customer = AVG({ FIXED [Region], [Customer ID] : SUM([Sales]) })

// Table calcs
Running Sales = RUNNING_SUM(SUM([Sales]))
% of Total = SUM([Sales]) / TOTAL(SUM([Sales]))
Sales Rank = RANK(SUM([Sales]))
```
Don't mix aggregate and non-aggregate in one expression ("Cannot mix aggregate and non-aggregate arguments with this function", or the IF variant "…comparisons or results in 'IF' expressions"): wrap with ATTR, aggregate both, or use an LOD.

## 5. Table calculations

Computed on the aggregated results in the view; **Compute Using** (Table across/down, Pane, Cell, or specific dimensions) defines addressing (along which dimensions it moves) and partitioning (where it restarts). Wrong running totals or percentages are almost always a Compute Using issue. They're affected by everything in the view and are applied late (only table-calc filters come after them).

## 6. Order of operations (why filters surprise people)

Extract filters → data source filters → context filters → sets, conditional and Top N filters, FIXED LODs → dimension filters → data blending → INCLUDE/EXCLUDE LODs → measure filters → totals → table calculations, forecasts and reference lines → table calc filters (e.g. a filter on a LOOKUP/INDEX calc, which hides marks without changing calculations). So a regular dimension filter does not affect a FIXED LOD unless you add the filter to context. The classic surprise: a Top 10 filter plus a Region filter shows fewer than 10 items, because Top N is computed before the Region filter: add Region to context.

## 7. Interactivity

Filters (show only relevant values, single vs. multi-select), parameters for user inputs (top N, metric switcher with a CASE calc, what-if), parameter actions, dashboard actions (filter, highlight, URL, go to sheet, set actions), sets for dynamic groups, tooltips with viz in tooltip.

## 8. Design

Start with the question; key numbers (BANs) top-left, trend and breakdown below; 3–5 views per dashboard; consistent colors with meaning (one highlight color, gray for context); avoid pie charts with many slices and dual axes that mislead; sort bars; label directly instead of legends where possible; fixed dashboard sizes or tested automatic sizing; device layouts for phones; titles that state the insight; accessibility (color-blind safe palettes, sufficient contrast).

## 9. Performance

Performance Recorder (Help → Settings and Performance in Desktop; on Server/Cloud append `?:record_performance=yes` to the view URL once a site admin enables it) to find slow queries and rendering; extracts with only needed data; fewer marks (avoid huge text tables); limit quick filters with many values (especially "only relevant values" and multi-select lists); prefer action filters; boolean/integer calcs over string calcs; avoid too many LODs on large live sources; use context filters to reduce data for subsequent steps when appropriate.

## 10. Publishing and security

Publish data sources separately for reuse and governance, schedule extract refreshes (Bridge for on-premises sources with Tableau Cloud), row-level security with user functions (`USERNAME()`, `ISMEMBEROF()`) or entitlement tables / virtual connections, permissions on projects, and certified data sources.

## 11. Common errors and surprises

Totals not matching (aggregation of aggregations: use LOD or set total aggregation), nulls from relationships/joins (unmatched keys, mismatched types), dates parsed wrong (locale; use DATEPARSE or MAKEDATE), duplicated values from joins (switch to relationships or deduplicate with LOD), and table calc percentages restarting unexpectedly (Compute Using).

## Output

Calculated fields and LOD expressions with explanations, Compute Using settings for table calcs, filter strategy using the order of operations, data model recommendations, dashboard layout with chart choices, performance fixes, and publishing/security setup.
