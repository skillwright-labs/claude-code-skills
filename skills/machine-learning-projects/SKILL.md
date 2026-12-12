---
name: machine-learning-projects
description: Plan, build, evaluate and debug machine learning models end to end with scikit-learn, PyTorch, XGBoost/LightGBM or Hugging Face. Covers problem framing, baselines, train/validation/test splits without leakage, feature pipelines, metrics that match the goal, cross-validation, tuning, error analysis, overfitting and class imbalance, and reproducible experiments. Use when someone is training a model, getting suspiciously good or bad results, choosing metrics, or turning a notebook into a reliable ML pipeline.
---

# Machine Learning Projects

## 1. Frame the problem before touching models

- What decision will the prediction drive, and what does a mistake cost (false positive vs. false negative)?
- Target definition: exactly what is predicted, at what moment, using only data available *at that moment*.
- Success metric tied to the goal (see §4) and a **baseline** to beat: majority class, last value, simple rules, or linear/logistic regression.
- Is ML even needed? Sometimes a rule or a SQL query is the right answer.

## 2. Splits and leakage (the #1 source of "too good to be true")

- Split **before** any fitting: train / validation / test. Fit scalers, encoders, imputers and feature selection on train only, ideally inside a `Pipeline`.
- Time-dependent data: split by time (`TimeSeriesSplit`), never randomly.
- Grouped data (same customer, patient, device): use `GroupKFold` so one entity isn't in both train and test.
- Leakage red flags: features created after the outcome, IDs or timestamps that encode the label, duplicates across splits, target-derived aggregates. If accuracy jumps suspiciously, check feature importance for a leaking column.
- Touch the test set once, at the end.

## 3. Build

```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

pre = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num_cols),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), cat_cols),
])
model = Pipeline([("pre", pre), ("clf", LogisticRegression(max_iter=1000))])
print(cross_val_score(model, X_train, y_train, cv=5, scoring="roc_auc").mean())  # binary target; multiclass: "roc_auc_ovr"
```
- Tabular data: gradient-boosted trees (XGBoost, LightGBM, CatBoost) are usually the strongest starting point after a linear baseline.
- Text/images/audio: start from a pretrained model (Hugging Face) and fine-tune, rather than training from scratch.
- Set random seeds and log versions of data, code and parameters (MLflow, Weights & Biases, or a simple CSV log).

## 4. Metrics

- Imbalanced classification: precision, recall, F1, PR-AUC; ROC-AUC for ranking. Accuracy is misleading when one class dominates.
- Choose the decision threshold from the cost of errors, not 0.5 by default. Check calibration if probabilities are used directly.
- Regression: MAE (robust, interpretable), RMSE (penalizes large errors), MAPE only when no actual values are near zero.
- Report uncertainty (CV mean ± std) and compare against the baseline.

## 5. Diagnose

- Train score ≫ validation score → overfitting: more data, regularization, simpler model, fewer features, early stopping.
- Both low → underfitting or weak features: better features, more capacity.
- **Error analysis**: look at the worst predictions by segment. Most gains come from data fixes and features, not model swaps.
- Class imbalance: class weights, threshold tuning, or resampling **inside** CV folds only: put SMOTE/RandomUnderSampler in an `imblearn.pipeline.Pipeline` (sklearn's `Pipeline` doesn't accept samplers) so resampling touches training folds only.
- Check fairness across relevant groups when predictions affect people (hiring, credit, health) and flag legal/ethical review needs.

## 6. Ship

Save the whole pipeline (preprocessing + model) as one artifact, write a small model card (data, metrics, limits, intended use), test inference on new raw inputs, and monitor input drift and performance after deployment.
