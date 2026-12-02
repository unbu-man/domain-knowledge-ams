# Autoregression, softmax, and cross-entropy

[Course index](../README.md) · 1:06–1:16

A language model picks a distribution over the next token given the tokens so far. Generation appends a token and repeats. The probability of a sequence with $T$ tokens factors as

$$
p(w_1,\ldots,w_T)=\prod_{t=1}^{T}p(w_t\mid w_{<t}),
$$

where $w_{<t}$ denotes the prefix before token $t$.

## Softmax

The model produces raw scores called **logits**. For logits $z_1,\ldots,z_V$, the model's predicted probabilities are

$$
q_i=\frac{\exp(z_i)}{\sum_{j=1}^{V}\exp(z_j)}.
$$

The lecture's scores $(2,-1,0.5,3,-2)$ become approximately $(0.249,0.012,0.056,0.678,0.005)$. The fourth token has the highest predicted probability. Greedy decoding selects it. Sampling draws an output according to all five probabilities.

## Cross-entropy

For a target distribution $P$ and model distribution $Q$,

$$
H(P,Q)=-\sum_i P_i\log Q_i=H(P)+D_{\rm KL}(P\Vert Q).
$$

With a one-hot target $y$, this becomes $-\log Q_y$. The training loss is usually the mean across target tokens. Lower loss means the model assigned higher probability to the observed targets on average. Perplexity is $e^{L}$ when $L$ is mean next-token cross-entropy using natural logs. Compare it across models with the same data split and tokenization.
