# My preferred style · EDA practicals

Use this as the default for coursework and notebook help. The [original TP notebooks](courses/eda/README.md#original-tps) show the reference style. The [short practice notebook](courses/eda/EDA_TP_Practice.ipynb) shows how to apply it.

| TP | What to follow |
| --- | --- |
| TP1 | Inspect the column types, filter the relevant rows, and show a small summary or plot |
| TP3 | Keep a copy when cleaning, print what changed, and note why you kept or removed flagged data |
| TP4 | Use recognizable names such as `PC1` and `PC2`, print retained variance, and explain the figure in one sentence |
| TP5 | Keep names such as `ks`, `wss`, and `bss`, compare candidates in a readable loop, and print the check or selected result |

## When writing or editing code

- Do one step per cell. Start with the existing variables and imports. Add a helper when it removes meaningful repetition.
- Use familiar Python tools such as pandas, NumPy, scikit-learn, SciPy, and the notebook’s existing plotting library.
- Show the calculation when it is the point of the exercise. For example, compute BSS from cluster sizes and distances to the overall mean, then check WSS + BSS against TSS.
- Follow the assignment’s existing steps. If only a TODO was requested, edit that cell or section. Give the short code first and explain the output in plain English.
- For figures, describe what the axes show, point to the visible evidence, and say what you can conclude from it.

## When the course uses R

Follow the short chunks in the [Time Series Analysis practical](courses/time-series/TSA_TP_Practice.Rmd). Use the course's R names and functions, show one plot or calculation at a time, and explain what the time plot, ACF, or residuals show. State the MA sign convention if you translate a lecture formula into R code.
