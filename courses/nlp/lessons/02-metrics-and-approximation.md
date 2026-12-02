# Metric spaces and universal approximation

[Course index](../README.md) · 0:28–0:46

A metric gives a distance between two elements. Distances are nonnegative, are zero exactly when the elements agree, are symmetric, and satisfy the triangle inequality.

| Objects being compared | Distance | Interpretation |
| --- | --- | --- |
| Vectors $a,b\in\mathbb{R}^d$ | $\sqrt{\sum_{j=1}^d(a_j-b_j)^2}$ | Straight-line distance |
| Continuous functions on a compact domain $D$ | $\max_{x\in D}\lvert f(x)-g(x)\rvert$ | Largest vertical gap |
| Continuous functions on $[-1,1]$ | $\frac12\int_{-1}^1\lvert f(x)-g(x)\rvert\,dx$ | Average absolute gap over the interval |

The lecture discusses approximation results by Cybenko and Hornik. The idea is that sums of the form

$$
g(x)=\sum_{j=1}^{m}a_j\,\sigma(w_j^\top x+b_j)
$$

can approximate continuous target functions on a compact domain under the relevant activation and distance assumptions. The recording illustrates uniform approximation and approximation in an $L^p$ distance. The existence of a close network leaves a practical question open: which weights will an optimizer find from finite data?

For the cosine example, the target is $\cos(x)$ and the model is $g_\theta$. A finite dataset of $N$ points leads to the empirical mean squared error

$$
L(\theta)=\frac1N\sum_{i=1}^{N}[g_\theta(x_i)-\cos(x_i)]^2.
$$

A held-out set of points can show whether the learned curve fits between the training points.
