# Data quality and preprocessing

[EDA index](README.md) · Lecture III, pp. 5–38 · TP3

Check the source, expected units, variable types, missing counts, impossible values, and duplicate rows before changing a dataset. Keep the original data or a copy so you can compare results.

| Missingness pattern | What it means |
| --- | --- |
| MCAR | Missingness does not depend on the data values |
| MAR | After accounting for observed information, missingness does not depend on the missing values |
| MNAR | Missingness still depends on unobserved information after accounting for observed data |

Compare missing and observed groups using the data you have. Similar distributions alone cannot establish MCAR. Decide whether to keep, drop, or impute based on what is missing and how the decision affects the question. For a predictive model, learn imputation and scaling values on training rows and apply the same fitted values to validation and test rows.

**TP3 · Heart failure data.** The supplied notebook treats zero as an invalid measurement in `RestingBP` and `Cholesterol`. It counts those values as missing, fills them with the corresponding medians, flags potential IQR outliers for inspection, and checks exact duplicates against the original data. Verify the meaning of zero for each dataset and column before applying this rule.

**TP3 · Abalone data.** A response outlier has a large residual relative to the fitted relation. A high-leverage row has an unusual predictor profile. An influential observation substantially changes the fit. Use studentized residuals, leverage, and influence diagnostics such as Cook’s distance to distinguish them. Check the record and compare results with and without a flagged row before deciding how to handle it.

Use one-hot encoding for nominal predictors when the method needs numeric features. Scale features when distances or unequal numerical units can influence the analysis. Record what you changed and why.
