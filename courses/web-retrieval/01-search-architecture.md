# Search engine architecture

[WR index](README.md) · Lecture 1, pp. 5–30 · Croft et al., Ch. 2

Information retrieval finds material that helps with a user’s information need. The query is the text they type. For example, a query such as “attendance report” could mean finding where to download a report or confirming who receives it. A search system can index documents and rank candidates before an assistant decides how to answer.

| Stage | Job | Example |
| --- | --- | --- |
| Acquire | Collect approved documents from a feed, directory, or crawler | Import product guides |
| Transform | Parse content, tokenize text, retain titles and other useful fields | Retain a guide’s section title and body |
| Index | Associate terms with document IDs and store useful statistics | Store postings, term counts, and document lengths |
| Retrieve and rank | Process a query, find candidates, and order them by estimated relevance | Return the best matching help articles |
| Evaluate | Compare results against relevance judgments | Check whether the right article appears in the first few results |

Acquisition, transformation, and indexing usually run ahead of the user’s query. Query processing and ranking run when the user searches. A document store contains full text and metadata. An index gives the search system a faster way to find candidate documents.

Use structured filters for facts with explicit fields, such as a product name or language. Use ranking to find relevant text. Always keep stable document IDs so a result can point to the original evidence.

**Apply it to a support bot.** First measure whether search returns the correct guide. Then assess the final answer using that guide. The retrieval and answer stages can fail for different reasons.
