---
name: r-statistics
description: Analyze data and run statistics in R, covering the tidyverse (dplyr, tidyr, readr, ggplot2), data cleaning, descriptive statistics, choosing and running tests (t-tests, chi-square, ANOVA, nonparametric tests), linear and logistic regression and checking assumptions, mixed models, reporting results in APA style, reproducible reports with Quarto or R Markdown, and fixing common R errors. Use when someone needs R code for an analysis, help picking a statistical test, interpreting R output, or making plots with ggplot2.
---

# R Statistics

## 1. Context

Research question and design (groups, repeated measures, observational vs. experimental), outcome and predictor types (continuous, binary, count, ordinal), sample size, the data's structure (`str()`, `glimpse()`), R and package versions, and the required reporting style. Confirm the analysis plan before running many tests (avoid fishing; adjust for multiple comparisons when needed).

## 2. Import and clean (tidyverse)

The native pipe `|>` needs R ≥ 4.1; install janitor if missing; `check_model` plots need the `see` package.
```r
library(tidyverse)
df <- read_csv("data.csv") |>
  janitor::clean_names() |>
  mutate(group = factor(group, levels = c("control", "treatment")),
         date = as.Date(date)) |>
  filter(!is.na(score))
count(df, group)
summary(df)
```
Check missingness (`summarise(across(everything(), ~ sum(is.na(.x))))`), duplicates, impossible values and factor levels before analysis; document every exclusion.

## 3. Choosing a test

| Question | Test (assumptions) | Alternative |
|---|---|---|
| 2 independent groups, continuous | Welch t-test `t.test(y ~ g, data)` | Wilcoxon rank-sum `wilcox.test` |
| Paired measurements | paired t-test `t.test(x, y, paired = TRUE)` (the formula form with `paired = TRUE` errors in R ≥ 4.4; use `t.test(Pair(x, y) ~ 1, data)`) | Wilcoxon signed-rank |
| 3+ groups | one-way ANOVA `aov`/`lm` (+ post hoc, e.g. Tukey) | Kruskal–Wallis |
| Two categorical variables | chi-square `chisq.test` (expected counts ≥ 5 in ~80% of cells, none < 1) | Fisher's exact |
| Continuous outcome, predictors | linear regression `lm` | robust/transformations |
| Binary outcome | logistic regression `glm(..., family = binomial)` | — |
| Counts | Poisson/negative binomial `glm` / `MASS::glm.nb` | — |
| Repeated/clustered data | mixed models `lme4::lmer`/`glmer` | GEE |
Welch's t-test is a sensible default (doesn't assume equal variances). Report effect sizes (e.g. `effectsize::cohens_d(score ~ group, data = df)`) and confidence intervals, not only p-values.

## 4. Regression checks

`summary(model)`, `confint(model)`, `broom::tidy(model, conf.int = TRUE)`; diagnostics with `plot(model)` or `performance::check_model(model)`: linearity, residual normality (matters less with large samples), homoscedasticity, influential points, multicollinearity (`performance::check_collinearity`). Logistic: report odds ratios (`exp(coef)`), check separation and events per predictor.

## 5. Plots (ggplot2)

```r
ggplot(df, aes(group, score)) +
  geom_boxplot(outlier.shape = NA) +
  geom_jitter(width = 0.15, alpha = 0.4) +
  labs(title = "Treatment group scored higher", x = NULL, y = "Score") +
  theme_minimal()
ggsave("scores.png", width = 6, height = 4, dpi = 300)
```
Show the raw data where feasible; label units; colour-blind-safe palettes (`scale_colour_viridis_d()`).

## 6. Reporting

APA-style example: "Treatment participants scored higher (M = 72.4, SD = 8.1) than controls (M = 66.0, SD = 9.3), Welch's t(97.6) = 3.67, p < .001, mean difference = 6.4, 95% CI [2.9, 9.9], d = 0.73." Use the actual numbers from output; never invent or round inconsistently. State assumptions checked, exclusions, and software/package versions (`sessionInfo()`). Correlation and regression on observational data show association, not causation.

## 7. Reproducibility

Quarto/R Markdown documents that run top to bottom, `set.seed()` for randomness, `renv` for package versions, relative paths in an RStudio project or with `here::here()`, raw data never edited by hand.

## 8. Common errors

"object not found" (typo, not created, column vs. object), "could not find function" (package not loaded), factor/character mix-ups, `NA` propagation (`na.rm = TRUE` deliberately), "non-numeric argument" (numbers read as text: check `read_csv` column types).

## Output

Runnable R code with comments, the reason for the chosen test and its assumptions, interpretation of the output in plain words, an APA-style results sentence using the actual output, and a publication-ready plot.
