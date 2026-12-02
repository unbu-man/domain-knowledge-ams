# Embeddings, recurrent models, and n-grams

[Course index](../README.md) · 1:16–1:42

An embedding looks up a learned vector for a token ID. Multiplying a suitable embedding matrix by the token's one-hot vector selects the same vector. Two different one-hot vectors are always at Euclidean distance $\sqrt2$. Learned embeddings can place tokens at different distances.

## Recurrent neural network

```mermaid
flowchart TD
    A["Current token embedding"] --> C["Update hidden state"]
    B["Previous hidden state"] --> C
    C --> D["Predict next token"]
    C --> E["State for next step"]
```

An RNN moves through the sequence one token at a time. For an embedding $x_t$ and previous hidden state $h_{t-1}$, the simple one-layer model uses

$$
h_t=\tanh(W_xx_t+W_hh_{t-1}+b_h),\qquad z_t=W_yh_t+b_y.
$$

The softmax of $z_t$ predicts the next token. The hidden state is the summary of past tokens carried forward through the sequence.

## Character training demo

The demo uses characters from a short English text about Alexander Grothendieck. Inputs and targets differ by one position. For example, an input window `NLP` from `NLP!` has the target window `LP!`.

| Setting | Value |
| --- | ---: |
| Embedding dimension | 32 |
| Hidden dimension | 128 |
| Context window | 32 characters |
| Vocabulary implied by the displayed count | 64 characters |
| Parameters displayed for the one-layer tanh demo | 30,912 |

With $V=64$, $d=32$, and $H=128$, the displayed parameter count is consistent with $Vd+Hd+H^2+H+VH+V=30{,}912$. A separate code excerpt on the lesson page shows an LSTM. Its gated recurrence has a different parameter count.

The demo shows training and validation loss and generates continuations of `Grothendieck`. The text above the chart says it shows a greedy continuation of 100 characters every 500 steps. On a small corpus, steadily improving training loss with validation loss that stalls or rises is evidence of possible memorization. The clip does not establish final losses.

## N-gram baseline

An n-gram model estimates the next token from the previous $n-1$ tokens by counting occurrences. A 3-gram model uses the previous two. Its context stays fixed. The RNN uses a learned hidden state to summarize context. Use the [character n-gram example](../examples/char_ngram.py) for a baseline with add-one smoothing. For Khmer, state explicitly whether tokens are Unicode code points, grapheme clusters, or subwords before comparing metrics.
