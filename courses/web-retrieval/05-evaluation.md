# Evaluate retrieval with judged queries

[WR index](README.md) · Lecture 6, pp. 12–35 · Manning et al., §8.3–8.4

A test collection has documents, queries, and relevance judgments. Write the user’s information need next to each query so assessors know what counts as a relevant result. Compare different methods using the same judgments and candidate corpus.

| Measure | Use it to ask |
| --- | --- |
| Precision | What share of retrieved items are relevant? |
| Recall | What share of the judged relevant items were retrieved? |
| F1 | How well do precision and recall balance? |
| P@k | How many of the first $k$ slots contain a relevant result, divided by $k$? |
| AP / MAP | How early and how consistently do relevant results appear across queries? |
| MRR | How early is the first relevant hit on average? |
| nDCG | How well does the ranking prioritize items with higher graded relevance? |

Given $TP$ relevant hits, $FP$ nonrelevant hits, and $FN$ missed relevant items, $P=TP/(TP+FP)$, $R=TP/(TP+FN)$, and $F_1=2PR/(P+R)$ when those denominators are positive. Agree on conventions for empty queries or results before comparing systems.

To calculate **average precision** for a query, add the precision at the ranks of retrieved relevant documents and divide by the **total** number of known relevant documents for that query. Missing relevant documents contribute zero, following Manning et al., §8.4. Lecture 6, p. 33 illustrates a ranking where all nine relevant items appear. The denominator matters when some are missing. MAP is the mean of the per-query AP values.

**Worked example.** The first four results have judgments `[1, 0, 1, 0]` and three documents in the collection are relevant. Then P@4 is $2/4=0.50$, R@4 is $2/3\approx0.67$, and AP for that returned list is $(1/1+2/3)/3\approx0.556$.

**For a product Q&A search.** Include clear in-scope, ambiguous, and out-of-scope queries. For answerable queries, judge which documents support the requested answer. For queries without a source, evaluate whether the system abstains or routes the question appropriately as a separate outcome.
