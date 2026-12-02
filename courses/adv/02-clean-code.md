# Clean code and modularization

[ADV index](README.md) · Clean Code lecture, pp. 3–29

For a data analysis, keep file reading, cleaning, analysis, and plotting in separate functions when they have different jobs. A Python module is a file you can import. A package groups related modules. Start with a single file when the work is small and split it when responsibilities become clearer.

| Course principle | What it looks like in code |
| --- | --- |
| Choose meaningful names | Use `missing_rate` for a fraction of missing values |
| Keep functions small | A function calculating a mean should return the mean |
| Make settings explicit | Pass a threshold as an argument or name it at the top |
| Explain intent | Add a docstring for an interface and a comment for a decision |
| Follow PEP 8 conventions | Use four spaces for indentation, `snake_case` for functions, `PascalCase` for classes, and group imports |

## Small practice example

```python
def mean_score(scores):
    """Return the arithmetic mean of a nonempty list."""
    if not scores:
        raise ValueError("scores must contain at least one value")
    return sum(scores) / len(scores)


assert mean_score([70, 80, 90]) == 80
```

## Debug a failing analysis

1. Reproduce the bug with the smallest input that still fails.
2. Read the traceback, starting with the exception and the nearest line in your code.
3. Inspect intermediate values with `print()` or a breakpoint. Use logging for messages you want to keep during normal runs.
4. Test the failing case and rerun the normal case.

A linter such as Flake8 checks for code and style issues. A formatter such as Black applies a consistent layout. Ruff has separate commands for linting and formatting. See the [course source index](README.md) for the lecture.
