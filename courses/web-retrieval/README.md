# WR · Information Web Retrieval and Analytics

Notes from Dorn Dawin’s lectures and the submitted practicals. Page numbers refer to the uploaded PDFs. Slide numbers for Web Crawling refer to the PPTX.

| What I need to do | Note | Course material |
| --- | --- | --- |
| Explain how search turns documents into results | [Search engine architecture](01-search-architecture.md) | Lecture 1 |
| Build tokens, term counts, or a bigram model | [Text processing, BoW, and n-grams](02-text-processing.md) | TP2 |
| Find documents that match a Boolean or phrase query | [Boolean and positional retrieval](03-boolean-retrieval.md) | Lecture 3 and TP3 |
| Rank documents using TF-IDF or BM25 | [Lexical ranking](04-ranking.md) | TP4 and Lecture 5 |
| Measure whether a ranking serves the query | [Retrieval evaluation](05-evaluation.md) | Lecture 6 |
| Explain the URL frontier, DNS cache, or duplicate detection | [Web crawling](06-web-crawling.md) | Lecture 7 and Khmer walkthrough |

[TP-style practice notebook](WR_TP_Practice.ipynb) · [Preferred coding style](../../TP_STYLE.md) · [Back to the knowledge base](../../README.md)

The practice notebook uses a small, invented support-document collection. It runs locally with Python’s standard library. The worked examples make the counts, postings, scores, and evaluation steps visible.

## Lectures

- Lecture 1 · Introduction to IR and Search Engine Architecture
- Lecture 3 · Boolean Retrieval and Inverted Index
- Lecture 5 · From TF-IDF to BM25
- Lecture 6 · Evaluation of IR Systems
- Lecture 7 · Web Crawling
- Khmer web crawling walkthrough

## Original TPs

- TP2 · Text Processing, BoW, and N-grams notebook
- TP3 · Boolean Retrieval and Inverted Index. Notebook · Assignment PDF
- TP4 · Scoring, TF-IDF, and Vector Space. Notebook · Assignment PDF

## Books

- Manning, Raghavan, and Schütze · Introduction to Information Retrieval. Start with Ch. 1–2 for Boolean and positional retrieval, §6.4.3 for weighting schemes, §8.4 for ranked evaluation, and Ch. 20 for crawling.
- Croft, Metzler, and Strohman · Search Engines: Information Retrieval in Practice. Start with Ch. 2–3 for architecture and crawling, §7.2.2 for BM25, and Ch. 8 for evaluation.
