---
name: excel-power-user
description: Solve Excel and Google Sheets problems with the right formulas and features, including XLOOKUP/INDEX-MATCH, dynamic arrays (FILTER, UNIQUE, SORT, LET, LAMBDA), SUMIFS/COUNTIFS, dates and text cleanup, pivot tables, Power Query, conditional formatting, data validation, charts, error fixing, and automation with VBA, Office Scripts or Apps Script. Use when someone needs a spreadsheet formula, wants to clean or summarize data in Excel or Sheets, gets #N/A/#VALUE/#REF errors, or wants to automate a spreadsheet task.
---

# Excel Power User

## 1. Ask first

Excel version (Microsoft 365 vs. 2016/2019 vs. Mac vs. web) or Google Sheets, since dynamic arrays, XLOOKUP and LAMBDA need recent versions; the layout (sheet names, columns, header row, sample rows); and whether the result should update automatically.

## 2. Formula toolbox

| Need | Excel 365 / Sheets | Older Excel |
|---|---|---|
| Look up a value | `=XLOOKUP(A2, Ids, Names, "Not found")` | `=IFERROR(INDEX(Names, MATCH(A2, Ids, 0)), "Not found")` |
| Sum/count with conditions | `=SUMIFS(Amount, Region, "West", Date, ">="&F1)` | same |
| Filter rows | Excel: `=FILTER(A2:D100, C2:C100="Open", "None")`; Sheets: `=IFNA(FILTER(A2:D100, C2:C100="Open"), "None")` | AutoFilter or helper columns |
| Distinct values | `=UNIQUE(A2:A100)` / `=SORT(UNIQUE(...))` | Remove Duplicates or pivot |
| Readable complex formulas | `=LET(rate, B1, qty, B2, rate*qty)` | helper cells |
| Text | Excel 365: `TEXTSPLIT`, `TEXTBEFORE`, `TEXTAFTER`; Sheets: `SPLIT`, `REGEXEXTRACT`; both: `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER` | `LEFT/MID/FIND`, Text to Columns |
| Dates | `EOMONTH`, `EDATE`, `NETWORKDAYS`, `DATEDIF` (undocumented in Excel; avoid the "MD" unit), `TEXT(date,"yyyy-mm")` | same |

Google Sheets extras: `QUERY`, `ARRAYFORMULA`, `IMPORTRANGE`, `REGEXMATCH/REGEXEXTRACT`, `SPLIT`.

Use **Tables** (Ctrl+T) and structured references (`Sales[Amount]`) so ranges grow automatically; lock references with `$` when copying formulas.

## 3. Fixing errors

- **#N/A**: lookup value not found: check extra spaces (`TRIM`), numbers stored as text (`VALUE` or multiply by 1), exact vs. approximate match.
- **#VALUE!**: wrong data type (text in a math operation, bad date text).
- **#REF!**: deleted cells/rows referenced; rebuild the reference.
- **#SPILL!**: something blocks the dynamic array's output range; clear the cells below/right.
- **#DIV/0!**: guard with `IF(B2=0, "", A2/B2)` or `IFERROR`, but don't hide real errors everywhere.
- Wrong totals: hidden rows (`SUBTOTAL(109, range)` ignores hidden and filtered rows; `SUBTOTAL(9, range)` ignores only filtered rows; `AGGREGATE` can also skip errors), text-numbers, or duplicate rows.

## 4. Summarize and clean

- **Pivot tables** for quick summaries (rows, columns, values, filters; group dates by month/quarter); refresh after data changes.
- **Power Query** (Data → Get Data) for repeatable cleaning: import, remove columns, split, unpivot, merge tables, change types, then refresh next month instead of redoing the work.
- **Data validation** dropdowns to stop bad input; **conditional formatting** to highlight exceptions (overdue dates, outliers, duplicates).

## 5. Charts

Pick the chart for the message (line for trends, bar for comparison, avoid 3D and pie charts with many slices); title states the takeaway; label axes; remove clutter (gridlines, legends when direct labels work).

## 6. Automation

- **VBA** (desktop Excel): macros for repetitive tasks; save as `.xlsm`; warn that macros from unknown sources can be dangerous.
- **Office Scripts** (Excel on the web and desktop with a Microsoft 365 business licence): TypeScript, can run from Power Automate.
- **Google Apps Script** for Sheets: custom functions, menus, triggers (time-driven, on edit).
- Before automating, check whether a formula, pivot or Power Query refresh already solves it.

## Output

The exact formula for the user's cell references, where to put it, a one-line explanation of each part, and a quick way to verify it (e.g. check against a filtered manual total). Offer the older-version alternative when the user's version is unknown.
