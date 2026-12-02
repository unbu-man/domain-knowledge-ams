# Differencing, transformations, and ARIMA

[TSA index](README.md) · Chapter 5, pp. 2–26 · Chapter 5 R examples · Cryer and Chan, Ch. 5 and Ch. 9

Check the original series for trend, seasonality, and changing spread. If a plausible deterministic mean explains the trend, fit it and analyze the residuals. When shocks accumulate over time, try differencing and check the new series before choosing a model.

With $B Y_t=Y_{t-1}$, the first difference is $(1-B)Y_t=Y_t-Y_{t-1}$. An ARIMA($p,d,q$) models the $d$-times differenced series as an ARMA($p,q$). For example, ARIMA($0,1,0$) with zero drift is a random walk. A nonzero mean in the first differences corresponds to drift in the levels.

| Goal | R expression |
| --- | --- |
| Compute consecutive changes once | `diff(y)` |
| Difference consecutive changes again | `diff(y, differences = 2)` |
| Compare each monthly value to the same month a year ago | `diff(y, lag = 12)` |
| Compute month-to-month log changes on positive data | `diff(log(y))` |

`diff(y, lag = 2)` computes $Y_t-Y_{t-2}$. Two successive differences compute $Y_t-2Y_{t-1}+Y_{t-2}$. Avoid unnecessary differencing. Recheck the level plot, transformed plot, and ACF.

For small relative changes, $\log(Y_t)-\log(Y_{t-1})$ approximates the fractional change. The exact percent change from a log difference $g_t$ is $100(e^{g_t}-1)$. The standard Box–Cox transform uses positive values and includes the log at $\lambda=0$.

## Forecast in time order

Fit using earlier values only, forecast the later values, and compare with a naïve or seasonal-naïve baseline on the same holdout. State the forecast horizon and error measure. Check residual autocorrelation before relying on fitted intervals.

**R detail.** Base R’s `stats::arima()` ignores `include.mean` when the model uses differencing. Specify a drift term explicitly if you intend to fit one, and include its future values when predicting with an external regressor. [R stats reference](https://cloud.r-project.org/doc/manuals/r-devel/packages/stats/refman/stats.html)
