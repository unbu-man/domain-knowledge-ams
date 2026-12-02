"""Fit cos(x) with a small neural network trained by mini-batch SGD."""

import argparse

import numpy as np


def forward(x, w1, b1, w2, b2):
    hidden = np.tanh(x @ w1 + b1)
    return hidden, hidden @ w2 + b2


def main(steps):
    rng = np.random.default_rng(42)
    x = np.linspace(-4, 4, 240).reshape(-1, 1)
    y = np.cos(x)
    train = np.arange(len(x)) % 5 != 0
    x_train, y_train = x[train], y[train]
    x_val, y_val = x[~train], y[~train]

    w1 = rng.normal(0, 0.5, size=(1, 24))
    b1 = rng.normal(0, 0.5, size=(1, 24))
    w2 = rng.normal(0, 0.2, size=(24, 1))
    b2 = np.zeros((1, 1))

    def report(step):
        _, train_predictions = forward(x_train, w1, b1, w2, b2)
        _, val_predictions = forward(x_val, w1, b1, w2, b2)
        train_mse = np.mean((train_predictions - y_train) ** 2)
        val_mse = np.mean((val_predictions - y_val) ** 2)
        print(f"step {step:4d} | train MSE {train_mse:.5f} | validation MSE {val_mse:.5f}")

    learning_rate = 0.015
    batch_size = 32
    report(0)
    for step in range(1, steps + 1):
        indices = rng.choice(len(x_train), size=batch_size, replace=False)
        x_batch, y_batch = x_train[indices], y_train[indices]
        hidden, predictions = forward(x_batch, w1, b1, w2, b2)

        output_gradient = 2 * (predictions - y_batch) / batch_size
        hidden_gradient = (output_gradient @ w2.T) * (1 - hidden ** 2)
        w2 -= learning_rate * (hidden.T @ output_gradient)
        b2 -= learning_rate * output_gradient.sum(axis=0, keepdims=True)
        w1 -= learning_rate * (x_batch.T @ hidden_gradient)
        b1 -= learning_rate * hidden_gradient.sum(axis=0, keepdims=True)

        if step % 500 == 0 or step == steps:
            report(step)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=2000)
    args = parser.parse_args()
    if args.steps < 1:
        parser.error("--steps must be positive")
    main(args.steps)
