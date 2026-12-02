# K-means, Ward, and cluster interpretation

[EDA index](README.md) · Lecture V, pp. 9–37 · TP5

K-means alternates between assigning observations to the nearest centroid and recomputing each centroid as the mean of its assigned observations. Pick meaningful features and scales first. Initial centroids affect the result, so the TP compares runs and uses multiple initializations.

For observation $x_i$, centroid $\mu_{g(i)}$, overall mean $\bar x$, and cluster size $n_g$:

$$
WSS=\sum_i\lVert x_i-\mu_{g(i)}\rVert^2,\qquad
BSS=\sum_g n_g\lVert\mu_g-\bar x\rVert^2,\qquad
TSS=\sum_i\lVert x_i-\bar x\rVert^2.
$$

**$TSS=WSS+BSS$** when the centers are the means of their assigned points. Compute all three in the same feature space. TP5 calculates TSS as the sum of feature variances with `ddof=0` times the number of rows. `KMeans.inertia_` gives WSS for fitted K-means. For Ward labels, calculate WSS from the assigned group means directly.

## Choose and interpret a useful k

- **Elbow:** Look for where WSS improvements start slowing. Start with $k=1$ for an elbow plot.
- **Silhouette:** With $a(i)$ the average dissimilarity to its own cluster and $b(i)$ the smallest average dissimilarity to another cluster, $s(i)=(b(i)-a(i))/\max(a(i),b(i))$. Values near one indicate clearer separation. Use candidate partitions with at least two clusters and fewer clusters than observations.
- **Compare consistently:** Lecture V, p. 18 and the early TP5 silhouette cell use squared Euclidean dissimilarities. The final housing comparison calls `silhouette_score` with its Euclidean default. Use the same metric for all candidates and methods in one comparison and record which you used.
- **Describe groups:** Use original feature values and counts for interpretation. If you plot clusters on PC1 and PC2, report the variance retained. A two-dimensional projection can hide separation visible in the fitted feature space.

Ward merges the pair of groups that adds the least within-cluster sum of squares. A dendrogram shows the sequence of merges, which you can cut into groups. The course also introduces graph-based spectral clustering for groups with nonconvex shapes.

**TP5 example.** Compare K-means and Ward on the same preprocessed housing sample, select candidate $k$ values with consistent metrics, then name clusters from original feature medians and inspect their sizes. Treat the labels as descriptions of the fitted dataset.
