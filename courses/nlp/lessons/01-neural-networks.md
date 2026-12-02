# Neural networks and PyTorch

[Course index](../README.md) · 0:00–0:28

The preface motivates learning how language models work and building models for Khmer. The first lesson treats a feed-forward neural network as a sequence of affine maps and activations.

For an input vector $x\in\mathbb{R}^{d_{\rm in}}$, an affine layer computes $z=Wx+b$. Here $W$ has shape $(d_{\rm out},d_{\rm in})$ and $b$ has $d_{\rm out}$ entries. A hidden layer then applies an activation $h=\sigma(z)$ elementwise. Without nonlinear activations, a series of affine layers reduces to one affine map.

```mermaid
flowchart TD
    A["Input vector"] --> B["Affine layer"]
    B --> C["Nonlinear activation"]
    C --> D["Output layer"]
```

The Architecture and Weight controls in the recording show how layer widths change the shape of the network and how weights connect successive layers.

| Activation | Formula | What it does |
| --- | --- | --- |
| ReLU | $\max(0,z)$ | Sets negative inputs to zero |
| SiLU | $z\,\mathrm{sigmoid}(z)$ | Gates the input smoothly |
| Sigmoid | $1/(1+e^{-z})$ | Maps a score into $(0,1)$ |
| Tanh | $\tanh(z)$ | Maps a score into $(-1,1)$ |
| Softplus | $\log(1+e^z)$ | Smoothly approximates ReLU |

In PyTorch, `nn.Linear(2, 3)` stores a $3\times2$ weight matrix and three bias terms. For a batch of shape `(8, 2)`, it produces `(8, 3)`. The same layer weights process each row. The recording shows how to access weights and biases and how to compose layers to produce a nonlinear curve.
