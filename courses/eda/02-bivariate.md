# Bivariate analysis

[EDA index](README.md) · Lecture II, pp. 9–39

Choose a measure based on the variable types and the question. Use a plot to see the shape behind the number.

| Variable pair | Measure | Plot and interpretation |
| --- | --- | --- |
| Quantitative and quantitative | Pearson correlation for linear association | Scatterplot. Check the slope, curvature, and unusual points |
| Ordinal or quantitative pairs | Spearman rank correlation for monotonic association | Scatterplot or rank plot. Check whether the trend moves mainly in one direction |
| Quantitative and categorical | Group summaries and $\eta^2$ | Grouped boxplots or violins. Compare medians, spreads, and overlap |
| Categorical and categorical | Contingency table, chi-square test, Cramér’s $V$ | Proportional or grouped bars. State the denominator used |

**Quantitative by group.** For groups $g$ with size $n_g$ and mean $\bar x_g$, $BSS=\sum_g n_g(\bar x_g-\bar x)^2$. When total variation is positive, $\eta^2=BSS/TSS$ is the share of variation accounted for by group mean differences. A value near zero means the group means explain little variation. Group distributions can still differ in other ways.

**Two categories.** Under independence, expected count $E_{ij}$ is the row total times the column total divided by $n$. Pearson’s $\chi^2=\sum_{ij}(O_{ij}-E_{ij})^2/E_{ij}$. With $r$ rows and $c$ columns, uncorrected Cramér’s $V=\sqrt{\chi^2/[n\min(r-1,c-1)]}$. The test addresses evidence against independence. The effect-size measure describes strength. Check expected counts and sample size before relying on the chi-square approximation.

**Course example.** For a Gapminder snapshot, plot GDP per capita against life expectancy for one year and compare Pearson and Spearman. Then compare life expectancy by continent with grouped boxplots. A relationship in the plot is evidence of association among observations. A causal interpretation requires a suitable design or additional assumptions.
