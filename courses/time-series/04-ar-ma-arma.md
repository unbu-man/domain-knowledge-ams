# Stationary models · AR, MA, and ARMA

[TSA index](README.md) · Chapter 4, pp. 3–50 · Cryer and Chan, Ch. 4 and Ch. 6 · Chapter 4 R examples

| Model | Main idea | Typical population pattern |
| --- | --- | --- |
| AR($p$) | Use $p$ lagged observations | ACF decays or oscillates. PACF cuts off beyond $p$ |
| MA($q$) | Use current and $q$ lagged innovations | ACF cuts off beyond $q$. PACF usually tails off |
| ARMA($p,q$) | Combine lagged observations and lagged innovations | Both often tail off |

The sample ACF and PACF are noisy. Use the patterns to generate candidates, then compare their fit and residual behavior on the same data.

## AR(1)

For the centered causal model $Y_t=\phi Y_{t-1}+e_t$, stationarity requires $|\phi|<1$. Then

$$
\mathrm{Var}(Y_t)=\frac{\sigma_e^2}{1-\phi^2},
\qquad \rho_k=\phi^k.
$$

With $\phi=0.7$, the first two autocorrelations are $0.70$ and $0.49$. With negative $\phi$, the signs alternate. For a higher-order causal AR model, check that the roots of the AR polynomial are outside the unit circle.

## MA(1) and sign conventions

Chapter 4 writes $Y_t=e_t-\theta e_{t-1}$. Then

$$
\gamma_0=\sigma_e^2(1+\theta^2),\qquad
\rho_1=-\frac{\theta}{1+\theta^2},\qquad \rho_k=0\quad(k>1).
$$

A finite MA model is weakly stationary for any finite coefficients with white-noise innovations. Invertibility is a separate property. For MA(1), $|\theta|<1$ selects the stable representation in terms of past observations. TD/TP 2 writes its example with a plus sign, so the lag-one sign follows that exercise’s equation.

**R translation.** Base R’s MA coefficients are written with a plus sign. To simulate the Chapter 4 model with $\theta=0.6$, use `arima.sim(list(ma = -0.6), n = 200)`. Use the lowercase argument name `ma`. [R stats reference](https://cloud.r-project.org/doc/manuals/r-devel/packages/stats/refman/stats.html)
