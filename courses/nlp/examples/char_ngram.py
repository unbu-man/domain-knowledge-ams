"""Train and evaluate a character n-gram language model."""

import argparse
from collections import Counter, defaultdict
import math
from pathlib import Path
import random
import unicodedata


TOY_TEXT = (
    "The team reads the course notes. The model learns from text. "
    "A language model gives a probability to each next character. "
    "The team studies the loss on text held out for validation. "
    "A smaller loss means the model gave more probability to the observed text. "
    "The model learns from examples and the team checks the results. "
    "The team reads a new example and checks the model's loss. "
)
UNKNOWN = "<UNK>"


def context_before(tokens, position, order):
    return tuple(tokens[max(0, position - order + 1):position])


def train_ngram(train, order):
    counts = defaultdict(Counter)
    for position, target in enumerate(train):
        counts[context_before(train, position, order)][target] += 1
    return counts


def evaluate(counts, val, vocabulary, order):
    val = [token if token in vocabulary else UNKNOWN for token in val]
    negative_log_likelihood = 0.0
    for position, target in enumerate(val):
        context = context_before(val, position, order)
        row = counts.get(context, Counter())
        denominator = sum(row.values()) + len(vocabulary) + 1
        negative_log_likelihood -= math.log((row[target] + 1) / denominator)
    return negative_log_likelihood / len(val)


def generate(counts, vocabulary, seed, length, order):
    rng = random.Random(42)
    tokens = list(seed)
    for _ in range(length):
        context = context_before(tokens, len(tokens), order)
        row = counts.get(context, Counter())
        weights = [row[token] + 1 for token in vocabulary]
        tokens.append(rng.choices(vocabulary, weights=weights, k=1)[0])
    return "".join(tokens)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text", type=Path, help="UTF-8 corpus file")
    parser.add_argument("--order", type=int, default=3)
    parser.add_argument("--seed", help="starting text for generation")
    parser.add_argument("--length", type=int, default=80, help="new code points")
    args = parser.parse_args()
    if args.order < 1 or args.length < 0:
        parser.error("order must be positive and length cannot be negative")

    try:
        corpus = args.text.read_text(encoding="utf-8") if args.text else TOY_TEXT
    except (OSError, UnicodeError) as error:
        parser.error(str(error))

    corpus = unicodedata.normalize("NFC", corpus)
    split = int(0.8 * len(corpus))
    train, val = corpus[:split], corpus[split:]
    if not train or not val:
        parser.error("the corpus must contain at least two Unicode code points")
    if args.order > len(train):
        parser.error("--order cannot exceed the training corpus length")

    vocab = set(train)
    counts = train_ngram(train, args.order)
    loss = evaluate(counts, val, vocab, args.order)
    print(f"train code points {len(train)} | validation code points {len(val)}")
    print(f"validation cross-entropy {loss:.4f} | perplexity {math.exp(loss):.2f}")

    seed = unicodedata.normalize("NFC", args.seed) if args.seed is not None else train[:8]
    print("sample:", generate(counts, sorted(vocab), seed, args.length, args.order))
