# Trend regression, seasonality, and residuals

[TSA index](README.md) · Chapter 3, pp. 3–59 · TD/TP 3 · Chapter 3 R examples

A deterministic trend is a systematic mean pattern such as a linear change or a regular seasonal cycle. A stochastic trend can arise from persistent shocks, as in a random walk. An apparently convincing regression line can fit one realization of a random walk, so inspect the residuals before interpreting the fitted trend.

| Mean pattern | Model | Typical R formula |
| --- | --- | --- |
| Constant | $Y_t=\mu+X_t$ | `y ~ 1` |
| Linear | $Y_t=\beta_0+\beta_1t+X_t$ | `y ~ t` |
| Quadratic | Add $\beta_2t^2$ | `y ~ t + I(t^2)` |
| Seasonal means | Give months distinct mean levels | `y ~ month`, with `month` a factor |
| Smooth annual pattern | Fit a cosine and a sine with period 12 | `y ~ cos(2*pi*t/12) + sin(2*pi*t/12)` |

In the linear model, least squares gives

$$
\hat\beta_1=\frac{\sum_t(t-\bar t)(Y_t-\bar Y)}{\sum_t(t-\bar t)^2},
\qquad \hat\beta_0=\bar Y-\hat\beta_1\bar t.
$$

Interpret the slope in units per time step. Compare AIC and BIC on the same response and observations with comparable likelihoods. A high $R^2$ can coexist with strong dependence in residuals.

## Read the residual plots

1. Plot residuals over time and look for missed trend, seasonality, or shifts.
2. Plot residuals against fitted values to check whether spread changes.
3. Read the ACF for remaining serial dependence. Individual sample spikes can occur by chance.
4. If normal errors matter, check a histogram or Q–Q plot. Normal-looking residuals can still be dependent.

**TD/TP 3 workflow.** Compare linear and quadratic fits for wages. For beer sales, start with seasonal means, then try adding a time trend. For prescription costs, use the month-to-month percentage changes before the harmonic fit. Assess each fit in the time plot and residual diagnostics.
