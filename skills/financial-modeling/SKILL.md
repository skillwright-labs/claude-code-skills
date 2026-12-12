---
name: financial-modeling
description: Build clear, auditable financial models in Excel or Google Sheets, including three-statement models, revenue builds, budgets and forecasts, unit economics, SaaS metrics, DCF valuation, scenario and sensitivity analysis, and model review for errors. Use when an analyst, founder, finance student or small-business owner needs a financial model, forecast, valuation or a check of an existing spreadsheet. Not for personal investment advice.
---

# Financial Modeling

## Boundaries

- Build and explain models; don't tell someone what to buy, sell or invest in personally. For personal financial decisions, suggest a licensed advisor.
- Never invent historical figures. Use the user's data or clearly labeled placeholder assumptions (`[ASSUMPTION]`) they must replace.
- Tax and accounting treatment varies by jurisdiction and standard (GAAP vs. IFRS); flag it rather than guessing.

## 1. Model design rules

- **Separate inputs, calculations and outputs.** Inputs on one sheet (blue font is the common convention for hard-coded inputs; black for formulas; green for links to other sheets).
- No hard-coded numbers inside formulas (`=B5*1.05` is wrong; reference a growth-rate input).
- One row = one line item with consistent formulas across the row; time runs left to right with a header row of periods.
- Keep signs consistent (e.g. costs negative or positive, never mixed) and state the convention.
- Add checks: balance sheet balances (assets − liabilities − equity = 0), cash flow ties to the change in cash, totals match subtotals. Show a single "all checks OK" cell.
- Avoid circular references where possible (e.g. compute interest on the opening balance); if needed, use a circuit-breaker switch.
- Document key assumptions next to inputs with sources.

## 2. Common builds

**Revenue build**: drivers, not a single growth %: e.g. customers × conversion × price, or units × price, or for SaaS: new MRR, expansion, contraction, churn.

**Three-statement model**: income statement → balance sheet → cash flow statement, linked: net income flows to retained earnings and to cash flow from operations; capex and depreciation link PP&E; working capital from days receivable/payable/inventory; debt schedule for interest and repayments; cash is the balancing output from the cash flow statement.

**Unit economics / SaaS**: CAC, LTV (gross-margin-based), LTV:CAC, payback period in months, gross and net revenue retention, burn multiple. Define each formula explicitly, since definitions vary between companies. Common versions: LTV = ARPA × gross margin % ÷ monthly churn rate; CAC payback (months) = CAC ÷ (ARPA × gross margin %); burn multiple = net burn ÷ net new ARR (lower is better).

**DCF**: forecast unlevered free cash flow (EBIT × (1 − tax) + D&A − capex − Δ working capital), discount at WACC, terminal value by perpetuity growth (growth below long-run nominal GDP) and/or exit multiple, then enterprise value → equity value (minus net debt, preferred stock and minority interest; plus non-operating assets) → per share on diluted shares (treasury stock method). Terminal growth must be below WACC; state whether you use end-year or mid-year discounting. Show the WACC build and the share of value in the terminal value.

**Budget vs. actual**: monthly budget, actuals, variance (amount and %), and a short explanation column for material variances.

## 3. Scenarios and sensitivity

- Base / upside / downside cases driven by a scenario switch on the inputs sheet.
- Data tables (or two-way sensitivity grids) for the 2–3 assumptions that matter most (e.g. growth × churn, WACC × terminal growth).
- Tornado-style ranking of which inputs move the output most.

## 4. Reviewing a model

Check, in order: the checks cells; hard-codes inside formulas; inconsistent formulas across a row; wrong ranges in SUM/lookup; sign errors; mismatched periods (monthly vs. annual rates); circularity; unit errors (thousands vs. units). Report each issue with its cell reference and the fix.

## Output

When file tools are available, build the workbook (e.g. openpyxl) with formulas, not pasted values, so the user can audit it. openpyxl writes formulas but doesn't calculate them: recalculate (e.g. LibreOffice headless) and read the check cells before saying the model balances. Otherwise give the sheet layout and exact formulas per row. Always list the key assumptions and the checks.
