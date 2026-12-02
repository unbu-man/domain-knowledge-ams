# TF-IDF, cosine similarity, and BM25

[WR index](README.md) · TP4, Problems 1–5 · Lecture 5, pp. 11–37

Term frequency $tf_{t,d}$ counts occurrences of term $t$ in document $d$. Document frequency $df_t$ counts documents containing the term. In TP4 the IDF is $\log_{10}(N/df_t)$ for terms in the collection’s vocabulary. Its term-frequency weight is $1+\log_{10}(tf)$ when $tf>0$ and zero otherwise.

## Cosine ranking

Represent the query and document in the same vocabulary and score the angle between their vectors:

$$
\cos(q,d)=\frac{q^\top d}{\lVert q\rVert_2\lVert d\rVert_2}.
$$

TP4 applies log TF times IDF to both query and document vectors. Lecture 5, p. 18 shows a different configuration named `lnc.ltc`. In that example, document weights use log TF without IDF, and query weights use log TF times IDF. Both sides are normalized. Record the variant before comparing scores. TP4 returns zero if either vector has zero norm.

## BM25

Lecture 5 uses a smoothed IDF and a saturating term-frequency factor:

$$
\mathrm{BM25}(q,d)=\sum_{t\in q}
\log\left(1+\frac{N-df_t+0.5}{df_t+0.5}\right)
\frac{tf_{t,d}(k_1+1)}{tf_{t,d}+k_1(1-b+b|d|/\mathrm{avgdl})}.
$$

- $k_1$ controls how quickly additional term occurrences give diminishing gains.
- $b$ controls length normalization. At $b=0$, length does not enter the term-frequency denominator.
- $|d|$ is the document’s token count and $\mathrm{avgdl}$ is the mean across the indexed collection. Use the same tokenizer for both.
- The lecture’s worked example uses $k_1=1.2$ and $b=0.75$. Tune on judged development queries if you have them.

**Apply it.** Compare cosine and BM25 on the same documents and queries. Inspect cases with short versus long documents, repeated words, and paraphrases. Lexical ranking needs term overlap after processing, so measure how often vocabulary mismatch stops it from finding a relevant guide.
