# Stationarity, white noise, and autocorrelation

[TSA index](README.md) · Chapter 2, pp. 3–25 · TD/TP 2

A weakly stationary process has a constant mean, finite constant variance, and autocovariance $\gamma_k=\mathrm{Cov}(Y_t,Y_{t-k})$ that depends only on lag $k$. The autocorrelation is $\rho_k=\gamma_k/\gamma_0$ when the variance $\gamma_0$ is positive. Strict stationarity concerns joint distributions under time shifts.

**White noise.** Use innovations with zero mean, constant variance $\sigma_e^2$, and zero autocovariance at nonzero lags. Independence is stronger than zero autocorrelation. A simulation using independent draws satisfies both properties.

## Random walk

For a random walk started at zero, $Y_t=Y_{t-1}+e_t$ with white-noise innovations. Then

$$
E(Y_t)=0,\qquad \mathrm{Var}(Y_t)=t\sigma_e^2,\qquad
\mathrm{Cov}(Y_t,Y_s)=\min(t,s)\sigma_e^2.
$$

The variance increases with $t$, so the level series is nonstationary. The first difference is the innovation. A single random walk can look upward or downward for a long period even when its mean is zero.

## TD/TP 2 · An MA(1) with a plus sign

In Exercise 2.4, $Y_t=e_t+\theta e_{t-1}$. Its variance is $(1+\theta^2)\sigma_e^2$, its lag-one covariance is $\theta\sigma_e^2$, and its higher-lag covariances are zero. Both $\theta=3$ and $\theta=1/3$ give $\rho_1=0.30$. ACF alone cannot distinguish these parameterizations. The [Chapter 4 note](04-ar-ma-arma.md) uses the minus sign from that lecture.

## Why dependence affects the sample mean

For $n$ observations of a weakly stationary process,

$$
\mathrm{Var}(\bar Y)=\frac{\gamma_0}{n}
+\frac{2}{n}\sum_{k=1}^{n-1}\left(1-\frac{k}{n}\right)\gamma_k.
$$

Positive weighted autocovariances increase the variance above the independent case with the same marginal variance. Negative weighted autocovariances can reduce it. This is the calculation behind TD/TP 2, Exercise 2.17.
