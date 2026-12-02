# Gradient descent and stochastic gradient descent

[Course index](../README.md) · 0:46–1:06

The gradient $\nabla L(\theta)$ points in the direction of steepest local increase in the usual Euclidean geometry. A gradient descent step is

$$
\theta_{t+1}=\theta_t-\eta\nabla L(\theta_t),
$$

where $\eta$ is the learning rate. The lecture uses a 3D surface and contour plot to show the trajectory. Its convergence argument uses strong convexity, a Lipschitz gradient, and a sufficiently small step. Neural-network losses generally need separate analysis.

```mermaid
flowchart TD
    A["Current parameters"] --> B["Compute loss gradient"]
    B --> C["Step opposite gradient"]
    C --> A
```

## Training with minibatches

Mini-batch SGD estimates the gradient from a subset of training examples. With 1,000 examples and batches of 20, one pass through the entire dataset gives 50 updates if each example is used once. An epoch is one pass through the training dataset. Sampling batches with replacement can revisit examples.

The PyTorch training loop in the recording computes predictions and the loss, clears old gradients, runs `loss.backward()`, and updates parameters without tracking that update in the gradient graph.

## Cosine training demo

- **Task:** Fit a curve to $\cos(x)$ from sampled input–target pairs.
- **Architecture shown in the interactive panel:** Widths $1\to40\to15\to1$, giving $40+40+600+15+15+1=711$ weights and biases.
- **Plots:** A cosine-versus-prediction graph, parameter heatmaps, training loss, and weight and bias norms. A matrix weight norm uses $\lVert W\rVert_F=\sqrt{\sum_{ij}W_{ij}^2}$.
- **What the clip shows:** Training starts and the prediction changes as more updates run. The clip moves on before the 40,000-step chart finishes.

The separate [cosine practice script](../examples/fit_cosine.py) trains a small NumPy model and prints actual training and validation MSE.
