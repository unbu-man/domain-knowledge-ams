# Boolean retrieval and the inverted index

[WR index](README.md) · Lecture 3, pp. 9–41 · TP3, Problems 1–5

An incidence matrix stores presence or absence for each term-document pair. An inverted index stores a dictionary of terms and a sorted postings list of matching document IDs for each term. **Document frequency** $df(t)$ is the length of that list. Seeing the same token twice in one document adds two to its term frequency, while its document frequency contribution is one.

Build the index by creating `(term, docID)` pairs, sorting them, removing duplicates, and grouping by term. For phrase search, also keep the positions at which each term occurs in each document.

| Query | How to process it |
| --- | --- |
| `a AND b` | Intersect the lists |
| `a OR b` | Merge the lists and keep each docID once |
| `a AND NOT b` | Walk the lists and keep IDs in A that are absent from B |
| `"a b"` | Keep a matching document only when a position for B is one greater than a position for A |

For two sorted lists of lengths $m$ and $n$, the two-pointer intersection runs in $O(m+n)$ time. When intersecting several lists, starting with the shortest is a practical heuristic to keep intermediate results small. TP3 compares the number of docID comparisons in different merge orders. If estimating the size of an OR result from the two document frequencies, their sum is an upper bound because a document can contain both terms.

**Practice.** If A has postings `[1, 3, 5]` and B has `[2, 3, 5]`, AND returns `[3, 5]` and A AND NOT B returns `[1]`. For a phrase you still need the positions. Use sorted-list merges when TP3 asks for them.
