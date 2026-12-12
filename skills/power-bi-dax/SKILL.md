---
name: power-bi-dax
description: Build and fix Power BI reports and models, covering Power Query (M) data preparation, star schema modelling (fact and dimension tables, relationships, cardinality and filter direction), a proper date table, DAX measures vs. calculated columns, filter context and row context, CALCULATE and context transition, time intelligence (YTD, prior year, rolling averages), common patterns (percent of total, ranking, running totals, distinct counts), variables, performance (VertiPaq, Performance Analyzer, DAX Studio), row-level security, report design best practices, refresh and gateways, and common errors. Use when someone writes DAX, designs a Power BI data model, gets wrong totals or blank values, or needs a faster or clearer report.
---

# Power BI and DAX

## 1. Context

Data sources and size, current model (tables, relationships; a screenshot of the model view helps), the measure or visual that's wrong (expected vs. actual numbers), Power BI Desktop/Service/Fabric context, licensing (Pro, Premium Per User, Fabric capacity affects features like refresh frequency and semantic model (dataset) size), and the exact error.

## 2. Model first (star schema)

Fact tables (events/transactions with numeric columns and keys) surrounded by dimension tables (Date, Customer, Product, Region). One-to-many relationships from dimension to fact, single-direction filtering by default (bidirectional only when needed; it causes ambiguity and performance issues). Avoid flat wide tables and snowflaked chains where possible; hide foreign keys and technical columns.

**Date table**: one continuous date table covering all dates, marked as a date table, related to fact date columns; use it for all time intelligence (not auto date/time, which you can turn off in options).

## 3. Power Query

Shape data before it reaches the model: remove unused columns early, set data types, unpivot crosstab data, merge to look up keys, keep query folding (transformations pushed to the source; check "View Native Query"), and parameterize source paths. Do row-by-row cleaning here, not in DAX calculated columns where possible.

## 4. Measures vs. calculated columns

Measures (calculated at query time, respond to filters) for aggregations shown in visuals; calculated columns (computed at refresh, stored, use memory) only for values needed to slice, filter or group by. Prefer explicit measures (`Total Sales = SUM(Sales[Amount])`) over implicit summarization.

## 5. Core DAX patterns

```dax
Total Sales = SUM ( Sales[Amount] )

Sales LY =
CALCULATE ( [Total Sales], SAMEPERIODLASTYEAR ( 'Date'[Date] ) )

Sales YoY % =
VAR Curr = [Total Sales]
VAR Prev = [Sales LY]
RETURN DIVIDE ( Curr - Prev, Prev )

Sales YTD = TOTALYTD ( [Total Sales], 'Date'[Date] )

% of All Products =
DIVIDE ( [Total Sales], CALCULATE ( [Total Sales], ALL ( 'Product' ) ) )

Product Rank =
IF (
    ISINSCOPE ( 'Product'[Product Name] ),          -- blank on total rows
    RANKX ( ALL ( 'Product'[Product Name] ), [Total Sales], , DESC, DENSE )
)

Sales FYTD = TOTALYTD ( [Total Sales], 'Date'[Date], "06-30" )   -- fiscal year ending 30 June

Rolling 3M Sales =
CALCULATE (
    [Total Sales],
    DATESINPERIOD ( 'Date'[Date], MAX ( 'Date'[Date] ), -3, MONTH )
)

Active Customers = DISTINCTCOUNT ( Sales[CustomerID] )
```
If the date table extends into the future, LY/YTD measures show values for dates with no sales yet: hide them with a flag column (e.g. `'Date'[HasSales]`) or `IF ( MAX('Date'[Date]) <= MAX(Sales[OrderDate]), … )`. Use `DIVIDE` (handles division by zero), variables for readability and performance, and format strings on measures.

## 6. Understanding context

- **Filter context**: the filters from visuals, slicers, rows/columns and CALCULATE modifiers.
- **Row context**: iterating rows (calculated columns, X functions like SUMX); it doesn't filter automatically.
- **Context transition**: CALCULATE (or a measure reference) inside a row context turns the current row into filters, which explains many "unexpected" results in iterators.
- **Totals** are calculated in the total's own filter context, not as the sum of visible rows: when totals look wrong, use an iterator (`SUMX(VALUES('Customer'[Customer]), [Measure])`) to sum per-row results deliberately.
- `ALL`, `ALLEXCEPT`, `REMOVEFILTERS`, `KEEPFILTERS` to control filters; `SELECTEDVALUE` for single selections with a default.

## 7. Performance

Performance Analyzer in Desktop, DAX Studio (server timings, VertiPaq Analyzer), reduce column cardinality (split datetime into date and time, remove unique IDs not needed), use integers for keys, avoid bidirectional relationships and complex calculated columns, prefer measures with variables, aggregate tables or DirectQuery/composite models for very large data, and incremental refresh for large fact tables.

## 8. Security, refresh and sharing

Row-level security roles with DAX filters on dimension tables (test with "View as"), object-level security where available, scheduled refresh with an on-premises data gateway for local sources, credentials in the Service, workspace roles and apps for distribution, sensitivity labels where used.

## 9. Report design

One message per page, key numbers top-left, consistent formats and colours, avoid pie charts with many slices, clear titles that state the insight, tooltips and drill-through for detail, accessible contrast and alt text, and bookmarks for guided views.

## 10. Common errors

Blank or repeated values in visuals (missing or inactive relationships, wrong filter direction), "A circular dependency was detected" (calculated columns referencing each other with CALCULATE), "The column … cannot be found" (wrong table reference or measure used as a column), wrong time intelligence (no proper date table, or using the fact table's date), many-to-many warnings (add a bridge/dimension table), and slow visuals (high-cardinality columns, complex iterators over big tables).

## Output

Star schema recommendations with relationship settings, Power Query steps, DAX measures with explanations of context, fixes for wrong totals or blanks, performance improvements backed by tool output, RLS setup, and report layout suggestions.
