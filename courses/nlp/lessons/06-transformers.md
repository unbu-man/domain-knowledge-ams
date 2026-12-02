# Decoder-only Transformers and chatbot fine-tuning

[Course index](../README.md) · 1:42–2:32

A decoder-only Transformer adds information to each position using attention and a feed-forward network. Token embeddings represent symbols. Positional embeddings tell the model where each symbol occurs.

## Causal self-attention

Using rows for token positions, let $Q=XW_Q$, $K=XW_K$, and $V=XW_V$. One head computes

$$
\mathrm{Attn}(Q,K,V)=\mathrm{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)V.
$$

The mask $M$ sets future-position scores to $-\infty$ before row-wise softmax. The query at the current position can then use itself and earlier positions to predict the next token. The head size $d_k$ scales the dot products. Multiple heads are computed in parallel, concatenated, and projected back to the embedding dimension.

```mermaid
flowchart TD
    A["Input X"] --> B["Normalize and apply attention"]
    A --> C["Residual sum Y"]
    B --> C
    C --> D["Normalize and apply FFN"]
    C --> E["Residual sum and block output"]
    D --> E
```

The block diagram shows pre-normalization and residual updates.

$$
Y=X+\mathrm{Attn}(\mathrm{LayerNorm}(X)),\qquad
X_{\rm next}=Y+\mathrm{FFN}(\mathrm{LayerNorm}(Y)).
$$

The FFN applies the same $124\to496\to124$ transformation independently at each position in the demo.

## Small Transformer in the recording

| Item | Value |
| --- | ---: |
| Vocabulary | 64 characters |
| Embedding width | 124 |
| Positional table / maximum context | 30 positions |
| Decoder blocks | 4 |
| Attention head size | 31 |
| Number of heads implied by the diagram | 4 |
| Batch size in the visible PyTorch code | 32 |
| Learning rate and optimizer in the code | $10^{-3}$, AdamW |
| Planned updates in the code | 10,000 |
| Evaluation interval in the code | 1,000 steps |

The parameter breakdown is $7{,}936$ token embeddings, $3{,}720$ position embeddings, $4\times185{,}752$ for the blocks, $248$ final normalization weights and biases, and $8{,}000$ for the language-model head. The total is **762,912**. The course labels the class `GPT2`; this count describes its classroom character model.

The interactive loss chart has a visible horizontal scale up to 4,000 steps. The table above describes the separate PyTorch configuration shown in the course. The recorded browser run ends before a final train/validation comparison is visible.

## From a language model to a chatbot

Pretraining teaches next-token prediction on text. Supervised fine-tuning continues training on examples of the desired behavior, such as a user's instruction and a good assistant response. When testing a Khmer chatbot, reserve unseen prompts so you can check whether it generalizes beyond examples from training.

The final slides discuss approximation results for Transformers and present a mathematical analogy about how language structure might affect learnability. The analogy is a research question. The recording shows no experimental result for that claim.
