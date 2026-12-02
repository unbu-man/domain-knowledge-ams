# Text processing, bag of words, and bigrams

[WR index](README.md) · TP2, Exercises 1–5

A **token** is an occurrence. A **type** is a distinct token value. For example, “report report export” has three tokens and two types.

TP2 moves from a first tokenizer to normalization, optional stop-word filtering and stemming or lemmatization, then explores subwords. Apply equivalent text-processing rules when you index documents and process queries. Test punctuation, numbers, and spelling variants from your own corpus before choosing the rules. For Khmer, choose and record a segmentation method because spaces alone do not reliably mark word boundaries.

## Bag of words

Represent each document with a count for every term in the vocabulary. The representation ignores order. Two sentences with the same counts can mean different things. A positional index retains token positions for phrase queries. A bigram represents two consecutive tokens.

## Bigram language model

With predecessor $u$, next token $w$, and count $c(u,w)$, the maximum-likelihood estimate is $P(w\mid u)=c(u,w)/c(u)$ for observed contexts. Add-$k$ smoothing gives

$$
P_k(w\mid u)=\frac{c(u,w)+k}{c(u)+k|V|}.
$$

Here $V$ is the allowed successor vocabulary. Include the end marker if you predict it, and exclude start markers that only serve as a context. Choose a fixed unknown-token rule when scoring text that contains unseen types.

Multiply conditional probabilities to score a token sequence, or add their logs to avoid numerical underflow. Perplexity is $\exp(-\sum_i \log P(w_i\mid u_i)/N)$ over the $N$ predicted tokens. An unseen bigram can give the unsmoothed model zero probability and infinite perplexity. Use the same tokenization and held-out data for comparisons.

**TP2 workflow.** Print a few tokens and counts, map documents to a shared vocabulary, compare your counts with the library result, then check whether smoothing assigns positive probability to an unseen transition.
