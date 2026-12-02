# AMS Domain Knowledge

Course notes and worked examples from Applied Mathematics and Statistics at ITC. Start with the problem you’re trying to solve, then open the lesson and check its sources.

| What I need to do | Where to look |
| --- | --- |
| Add a lesson to Git, work on a branch, or handle a merge conflict | [ADV · Git](courses/adv/01-git.md) |
| Clean up a Python script or debug a failed calculation | [ADV · Clean code](courses/adv/02-clean-code.md) |
| Organize dataset behavior in a class or reuse a common interface | [ADV · OOP](courses/adv/03-python-oop.md) |
| Prepare a Khmer instruction dataset or decide which checkpoint to test | [ADV · Supervised fine-tuning](courses/adv/04-supervised-fine-tuning.md) |
| Understand project success, trade-offs, and how software moves from idea to maintenance | [Project Management · Foundations and SDLC](courses/project-management/01-foundations-and-sdlc.md) |
| Choose a project and write its charter | [Project Management · Integration and selection](courses/project-management/02-integration-and-selection.md) |
| Turn a proposed feature into a requirement, work package, and acceptance test | [Project Management · Scope](courses/project-management/03-scope.md) |
| Sequence tasks and find the project’s earliest finish | [Project Management · Schedule](courses/project-management/04-schedule.md) |
| Tell whether a project is behind schedule and over budget | [Project Management · Earned value](courses/project-management/05-earned-value.md) |
| Explain cross-entropy, an RNN, or a Transformer | [NLP course index](courses/nlp/README.md) |
| Match a plot or statistic to one variable | [EDA · Univariate](courses/eda/01-univariate.md) |
| Compare relationships between two variables | [EDA · Bivariate](courses/eda/02-bivariate.md) |
| Handle missing values, outliers, and high leverage | [EDA · Preprocessing](courses/eda/03-preprocessing.md) |
| Reduce features and explain the result | [EDA · PCA](courses/eda/04-pca.md) |
| Compare K-means and Ward, or check WSS + BSS | [EDA · Clustering](courses/eda/05-clustering.md) |
| Explain document indexing and the query pipeline | [WR · Search architecture](courses/web-retrieval/01-search-architecture.md) |
| Tokenize text, build bag-of-words, or calculate a bigram probability | [WR · Text processing](courses/web-retrieval/02-text-processing.md) |
| Build a term or positional index and answer Boolean queries | [WR · Boolean retrieval](courses/web-retrieval/03-boolean-retrieval.md) |
| Rank search results with TF-IDF or BM25 | [WR · Lexical ranking](courses/web-retrieval/04-ranking.md) |
| Compare retrieval quality with precision, recall, or MAP | [WR · Evaluation](courses/web-retrieval/05-evaluation.md) |
| Explain the URL frontier, DNS caching, or crawl scheduling | [WR · Web crawling](courses/web-retrieval/06-web-crawling.md) |
| Read a time plot and identify trend or seasonality | [TSA · Introduction](courses/time-series/01-introduction.md) |
| Check stationarity or derive an autocorrelation | [TSA · Stationarity and ACF](courses/time-series/02-stationarity-and-acf.md) |
| Fit a time trend and interpret residuals | [TSA · Trend regression](courses/time-series/03-trend-regression.md) |
| Distinguish AR, MA, and ARMA or check the MA sign in R | [TSA · Stationary models](courses/time-series/04-ar-ma-arma.md) |
| Difference a series, fit ARIMA, and compare with a baseline | [TSA · ARIMA](courses/time-series/05-differencing-and-arima.md) |

Course indexes: [ADV](courses/adv/README.md) · [Project Management](courses/project-management/README.md) · [NLP](courses/nlp/README.md) · [EDA](courses/eda/README.md) · [Web Retrieval](courses/web-retrieval/README.md) · [Time Series Analysis](courses/time-series/README.md).

## Use it with any AI chat

You can browse the Markdown in GitHub or open this folder locally. From a local Git checkout, `git grep -in 'seasonality' -- courses` finds matching lines across the notes.

Paste the relevant section of [AI_INSTRUCTIONS.md](AI_INSTRUCTIONS.md), the note you want the AI to use, and your question. For coding questions, also include [TP_STYLE.md](TP_STYLE.md) or a short cell from the relevant practical. For example:

> Use my ADV fine-tuning note and the loss values below. Explain which checkpoint I should test. Use short English. If you need an outside source, tell me what it adds and link it.

## Add a lesson yourself

1. Create a Markdown file under the relevant course, for example `courses/adv/05-my-topic.md`.
2. Write when you would use it, the principle or formula, one small example, and the source and page number.
3. Add it to that course's index and link it from this README under a question you would ask at work.
4. Commit your changes with a message such as `Add train/validation split notes`.
