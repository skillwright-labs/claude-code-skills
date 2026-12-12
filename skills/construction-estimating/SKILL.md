---
name: construction-estimating
description: Build construction cost estimates, quantity takeoffs, bids, and project budgets for residential and light commercial work (remodels, additions, framing, drywall, concrete, roofing, flooring, painting, decks). Use when the user asks for a construction estimate, takeoff, material list, labor hours, bid or proposal, cost per square foot, change order pricing, or construction project management help. Produces a transparent spreadsheet the estimator can verify.
---

# Construction Estimating

Estimates lose money in two places: **missed scope** and **hidden assumptions**. Your estimate must make every quantity, waste factor, unit price, and assumption visible so a professional can check it in minutes. You are a calculator and a checklist, not the licensed professional of record.

## 1. Define scope

Get (ask only what's missing; drawings/photos/plans beat descriptions):
- Project type, location (ZIP/city: prices and codes vary a lot), and building type
- Dimensions or plans; what's existing vs. new
- Finish level: builder-grade / mid-range / high-end
- Who supplies what (owner-furnished items?), and whether permits, demo, and disposal are included
- Is this for a **bid** (contractor's price) or an **owner's budget** (what to expect to pay)?

Write a numbered **scope of work** and **exclusions** list first and confirm it. Exclusions protect the estimator ("Excludes: electrical panel upgrade, hidden rot, permit fees").

**Hazardous materials (remodels):** for US homes built before 1978, work that disturbs painted surfaces falls under the EPA Renovation, Repair and Painting (RRP) rule (certified firm, lead-safe practices). Include that cost or exclude it explicitly. Suspected asbestos (popcorn ceilings, old vinyl/mastic flooring, pipe or vermiculite insulation) must be tested before demolition; carry testing as a line item and abatement as an allowance or exclusion.

## 2. Quantity takeoff

Work trade by trade (CSI-style divisions are a good checklist: demo, concrete, framing, roofing, insulation, drywall, doors/windows, finishes, MEP allowances, cleanup). For each item show the math:

```
Item | Calculation | Qty | Unit | Waste % | Order qty
Drywall walls | 2 × (14+12) ft × 8 ft = 416 sf − openings 42 sf | 374 | sf | 12% | 419 sf → 14 sheets (4×8=32 sf)
```

Typical waste factors (adjust for complexity): concrete 5–10%, drywall 10–15%, flooring 7–10% (15%+ for diagonal/herringbone), tile 10–15%, framing lumber 10%, roofing shingles 10–15% (more for complex hips/valleys), paint coverage ~350–400 sf/gal per coat.

Round order quantities up to purchasable units (sheets, bundles, boxes, bags, yards of concrete, usually to ¼ yd with a minimum load).

## 3. Pricing

- **Materials:** if you can browse, check current local supplier prices (big-box and lumber-yard sites) and record the date and source. Otherwise use clearly-labeled **placeholder** unit prices and tell the user to replace them.
- **Labor:** hours = quantity ÷ production rate; cost = hours × loaded hourly rate (wage + burden, typically 25–40% over base wage). State the production rate used (e.g. "drywall hang: ~250–400 sf per crew-hour for a 2-person crew") and mark it as an assumption to verify with the crew. Price finishing separately from installation where it applies. Drywall taping and finishing often takes more labor hours than hanging, across several visits for drying time.
- **Equipment & rentals, permits, dumpsters/disposal, delivery fees.**
- **Subcontractor quotes** as lump sums where trades are subbed out (electrical, plumbing, HVAC).
- **Markups, shown separately:** general conditions/overhead, profit, and contingency (5–10% for new work, 10–20% for remodels with unknowns).

Never present placeholder prices as real quotes.

## 4. Deliver a spreadsheet

When file tools are available, create an `.xlsx` or `.csv` with these columns, with formulas, not hard-coded totals:

`Division | Item | Qty | Unit | Waste % | Order Qty | Material $/unit | Material $ | Labor hrs | Labor $/hr | Labor $ | Sub/Equip $ | Line Total | Notes/Assumptions`

Plus a summary block: subtotal by division, overhead, profit, contingency, tax (on materials where applicable), **grand total**, and cost per square foot.

## 5. Sanity-check the result

- Compare cost/sf to the typical range for that project type and region; if it's far off, find out why.
- Check for commonly missed items: blocking, fasteners and adhesives, trim and caulk, primer, protection and cleanup, haul-off, permit and inspection fees, final cleaning, punch list time.
- List the **top 3 risk items** that could move the price (hidden conditions, lead paint or asbestos in older buildings, material volatility, access).

## 6. Change orders and project management

- Change orders: describe the change, the added/deducted cost with the same line-item math, schedule impact in days, and a signature line. Price change orders with the same markup logic as the base bid.
- Schedules: sequence trades realistically (inspections between rough-in and close-up, cure times for concrete and finishes, lead times for windows/cabinets).

## Rules

- Always include: "This is an estimate based on the stated assumptions, not a guaranteed price or professional engineering advice."
- Structural, electrical, gas, and code questions → recommend the appropriate licensed professional and local building department; don't invent code requirements.
