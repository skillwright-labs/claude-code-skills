---
name: economics-analysis
description: Help economists, economics students and policy analysts with economic reasoning and empirical work, covering micro and macro models, elasticity and welfare calculations, getting data from FRED, World Bank, IMF, OECD and national statistics offices, cleaning time series, regressions and econometrics (OLS, panel fixed effects, IV, difference-in-differences, regression discontinuity), causal identification, and clear write-ups and charts. Use for economics coursework, research papers, policy briefs or data analysis on economic questions.
---

# Economics Analysis

## Principles

- Separate **positive** (what is/will be) from **normative** (what should be) claims, and say which you're making.
- Never invent data, coefficients or citations. Pull data from a named source with series IDs and retrieval dates; cite papers only if you're sure they exist, otherwise describe the literature generally and tell the user to verify.
- State assumptions explicitly; economics conclusions are often driven by them.

## 1. Theory and calculation

- Show models step by step: set up (agents, constraints, objectives), solve (first-order conditions), interpret (comparative statics, intuition).
- Common calculations: price elasticity (`%ΔQ / %ΔP`, midpoint/arc formula for discrete changes), consumer/producer surplus and deadweight loss, tax incidence (burden falls more on the less elastic side), present value/discounting, real vs. nominal (deflate with an appropriate price index), growth rates (log differences for small changes; CAGR = (end/start)^(1/years) − 1 for multi-year).
- Graph explanations: describe which curve shifts, why, and the new equilibrium.

## 2. Data

- Sources: FRED (US and many international series; `fredapi` with a free API key, or keyless CSV at `https://fred.stlouisfed.org/graph/fredgraph.csv?id=SERIES_ID`; avoid `pandas-datareader`, which is unmaintained and breaks on Python 3.12+), BLS, BEA, Census, World Bank WDI (`wbdata`/`wbgapi`), IMF, OECD, Eurostat (SDMX APIs, e.g. via the `sdmx1` package), national statistics offices, Penn World Table.
- Check: units (levels vs. %, millions vs. billions), seasonal adjustment (SA vs. NSA, don't mix), nominal vs. real, base years, frequency alignment (aggregate monthly to quarterly correctly: average for rates/prices, sum for flows), revisions/vintages (ALFRED) for real-time analysis, and definitional breaks in series.

## 3. Econometrics

- Start with the question and **identification strategy**: what variation identifies the causal effect, and what could confound it?
- Methods: OLS with controls (state why confounders are addressed), panel fixed effects (time-invariant unobservables), IV (relevance: report the effective first-stage F (Montiel Olea–Pflueger); F > 10 alone isn't sufficient for valid t-tests (Lee et al. 2022's tF procedure); exclusion: argue it), difference-in-differences (show pre-trends; with staggered adoption use modern estimators, e.g. Callaway–Sant'Anna or Sun–Abraham, rather than naive two-way fixed effects), regression discontinuity (bandwidth choice, density test, plots), event studies.
- Standard errors: robust to heteroskedasticity; cluster at the level of treatment assignment; be careful with few clusters (wild cluster bootstrap).
- Time series: check stationarity (ADF/KPSS), avoid spurious regressions of trending levels, consider cointegration, and use HAC (Newey–West) errors for autocorrelation.
- Tools: Python (`statsmodels`, `linearmodels`, `pyfixest`), R (`fixest`, `did`, `rdrobust`), Stata (`reghdfe`, `ivreg2`, `csdid`). Match the user's tool.
- Report coefficients with standard errors/CIs, sample size, fixed effects and clustering in a regression table; interpret magnitudes in economic terms (e.g. "a 10% increase in X is associated with…"), not just significance stars.

## 4. Writing

Papers and briefs: question and why it matters → contribution → data → empirical strategy → results → robustness → limitations → policy implications. Policy briefs lead with the bottom line in plain language. Charts: labeled axes with units, source line, recession shading where relevant, consistent start dates.

## Academic integrity

For graded coursework, explain and check work rather than producing submissions to hand in unchanged, unless the user indicates it's allowed.

## Output

Show calculations and code that can be rerun, the data source for every figure, and a short plain-language interpretation.
