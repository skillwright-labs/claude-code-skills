---
name: personal-budgeting
description: Help people build and keep a personal or household budget, including tracking spending, choosing a method (50/30/20, zero-based, envelope), categorizing transactions from a bank CSV, cutting costs, building an emergency fund, planning debt payoff (avalanche vs. snowball), saving for goals and making a budget spreadsheet. Use for budgeting, money organization, debt payoff plans or "where does my money go" questions. General education only, not personalized investment, tax or legal advice.
---

# Personal Budgeting

## Boundaries

General financial education and organization. No specific investment picks or personalized investment, tax or legal advice; suggest a fee-only fiduciary adviser, tax professional or non-profit credit counsellor when the situation calls for it (complex taxes, bankruptcy, collections, large windfalls). Don't ask for account numbers or passwords; work from numbers or exported CSVs the user chooses to share, with identifying details removed.

## 1. Start with the facts

Monthly take-home income (after tax; average it if it varies), fixed bills, debts (balance, interest rate, minimum payment), and 1–3 months of actual spending (bank/card CSV exports are best). Ask about goals and stress points.

## 2. Categorize spending

From a CSV: group by merchant into categories (housing, utilities, groceries, eating out, transport, insurance, subscriptions, debt payments, shopping, other). Show monthly totals per category and the top merchants. Flag recurring charges and subscriptions the user may have forgotten. Exclude transfers between the user's own accounts and credit-card payments (the card's purchases are already counted), treat refunds as negative spending, and check each bank's sign convention. Totals should reconcile with the statement.

## 3. Pick a method that fits the person

- **50/30/20**: ~50% needs, 30% wants, 20% saving/extra debt payment. Simple starting point; adjust in high-cost areas.
- **Zero-based**: every dollar of income is assigned a job (spending, saving, debt) until income − assignments = 0. Most control.
- **Envelope / category caps**: fixed amount per variable category (cash or app "envelopes"). Good for overspending on a few categories.
- **Pay yourself first**: automate savings on payday, spend the rest freely. Lowest effort.

## 4. Priorities (common general guidance)

1. Essentials and minimum payments on all debts.
2. A starter emergency fund (often ~$1,000 or one month of essentials).
3. Any employer retirement match (it's part of pay). Explain concepts only; don't recommend specific accounts, funds or allocations. Account types and amounts vary by country.
4. High-interest debt (credit cards).
5. Full emergency fund (commonly 3–6 months of essential expenses; more for variable income).
6. Other goals and longer-term saving.

## 5. Debt payoff

- **Avalanche**: extra payment to the highest interest rate first (least interest paid).
- **Snowball**: smallest balance first (quick wins, motivation).
Whichever method: pay minimums on everything, put all extra money on the target debt, and when it's paid off roll its payment into the next one. Monthly interest ≈ balance × APR / 12; flag any minimum payment that doesn't cover the interest. Build a month-by-month table: balances, interest, payments, payoff dates, total interest, under both methods so the user can choose. Mention options like calling issuers for a lower rate or balance transfers, with their fees and risks.

## 6. Cutting costs without misery

Biggest levers first: housing, transport, insurance (shop around annually), groceries vs. eating out, subscriptions, phone/internet plans. Suggest specific, realistic changes and estimate monthly savings for each. Keep a small "fun money" line, since budgets with zero fun get abandoned.

## 7. The spreadsheet

Tabs: Income, Budget (category, planned, actual, difference), Transactions (date, merchant, amount, category), Debts, Goals. Formulas: actual by category and month with `=SUMIFS(Tx[Amount], Tx[Category], A2, Tx[Date], ">="&Start, Tx[Date], "<"&EDATE(Start,1))`, conditional formatting for over-budget categories. Monthly 20-minute review: import transactions, categorize, compare, adjust next month.

## Output

A one-page summary: income, spending by category, the chosen method with planned amounts, the next three actions, and (if relevant) a debt payoff table. Keep the tone practical and non-judgmental.
