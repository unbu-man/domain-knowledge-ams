# Principal component analysis

[EDA index](README.md) · Lecture IV, pp. 9–30 · TP4

PCA finds perpendicular directions that capture successively smaller amounts of variation. The principal direction is a vector of feature weights. A principal component score is an observation’s coordinate along that direction.

Let $Z$ be centered data. Use standardized data in $Z$ when variables have different units and you want comparable influence from their scales. If $V_k$ contains the first $k$ principal directions, the scores are $ZV_k$ and the rank-$k$ reconstruction in the centered or standardized space is $ZV_kV_k^\top$. Undo the original scaling and centering to express a reconstruction in the original units.

| Question | What to read |
| --- | --- |
| How much information did I keep? | Sum the explained variance ratios of the retained components |
| Which features help describe a component? | Read feature-score correlations or contributions. State which definition of loading you use |
| Is a variable represented well on a two-PC plot? | Check arrow length in the correlation circle. A short arrow calls for caution |
| Which observation drives a component? | Check the squared score divided by the sum of squared scores on that component |
| Is an observation represented well by one component? | Use its squared score divided by its total squared distance from the center, when that distance is positive |

If $\lambda_j$ is the variance along PC $j$, its explained variance ratio is $\lambda_j/\sum_\ell\lambda_\ell$. A correlation circle uses $\mathrm{corr}(X_j,PC_1)$ and $\mathrm{corr}(X_j,PC_2)$ as arrow coordinates. In TP4, the variable contribution on one component is the squared feature-score correlation divided by the sum of squared correlations on that component, expressed as a percentage.

**TP4 example.** Compare the original features in USArrests or Auto-MPG, standardize the numeric columns, and plot the scree curve. Report the retained variance and describe which features point together or oppose one another. Component signs can flip without changing the underlying direction. Orient a plot consistently if you compare it with another run.

The last section uses VARCLUS to group **variables** and select representatives. In an observation score plot, each point instead represents a **row**.
