# NLP Course Knowledge Base

Study notes based on Vanny Khon's *Language Modeling: A Mathematical Perspective* at the Institute of Technology of Cambodia. The source is a 2:32 screen recording of the course viewer. Timestamps are approximate.

| When you need to… | Read | Recording |
| --- | --- | --- |
| Understand layers, activation functions, or tensor shapes | [1. Neural networks and PyTorch](lessons/01-neural-networks.md) | 0:00–0:28 |
| Compare two functions or understand what a neural network can approximate | [2–3. Metric spaces and universal approximation](lessons/02-metrics-and-approximation.md) | 0:28–0:46 |
| Train a model and interpret a loss curve | [4. Gradient descent and SGD](lessons/03-gradient-descent.md) | 0:46–1:06 |
| Turn logits into probabilities and compute prediction loss | [5–6. Autoregression, softmax, and cross-entropy](lessons/04-autoregression-and-loss.md) | 1:06–1:16 |
| Model a sequence, count parameters, or build a simple baseline | [7–8. Embeddings, RNNs, and n-grams](lessons/05-rnn-and-ngrams.md) | 1:16–1:42 |
| Explain attention, read Transformer code, or compare pretraining with fine-tuning | [9–10. Transformers and fine-tuning](lessons/06-transformers.md) | 1:42–2:32 |

## Run two small examples

The examples are original practice code. The cosine demo uses NumPy. The n-gram demo uses Python's standard library.

```bash
python -m pip install -r examples/requirements.txt
python examples/fit_cosine.py
python examples/char_ngram.py
python examples/char_ngram.py --text path/to/your-corpus.txt --order 3
```

For your Khmer NLP project, start with the n-gram baseline, then compare it with a learned model using the same corpus split and tokenization.

## Source coverage

The clip shows the cosine training plots, an RNN demo, and a small decoder-only Transformer demo. It does not show a complete training run with final metrics, the full source repository URL, or a downloadable checkpoint. Refer to the original course viewer for its interactive controls and complete code.

[Back to the knowledge base](../../README.md)
