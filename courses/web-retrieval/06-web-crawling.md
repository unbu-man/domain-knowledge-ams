# Web crawling and the URL frontier

[WR index](README.md) · Lecture 7, slides 3–16 · Khmer crawling walkthrough · Manning et al., Ch. 20

A crawler begins with seed URLs. It fetches eligible pages, parses their text and links, stores useful content for indexing, and queues newly discovered URLs for later visits. The **frontier** holds pending URLs and helps choose when a host can be contacted again.

```mermaid
flowchart TD
    A["Seed URLs"] --> B["URL frontier"]
    B --> C["Check host policy"]
    C --> D["Fetch and parse"]
    D --> E["Store text for indexing"]
    D --> F["Normalize and deduplicate links"]
    F --> B
```

| Part | Why it matters |
| --- | --- |
| DNS cache | Reuses hostname lookups while they are fresh. Expired mappings need a refresh |
| Crawl policy and politeness | Apply the host’s robots rules and pace requests per host |
| Parsing and storage | Extract text, links, and metadata. Record fetch results so the index can be refreshed |
| URL and content deduplication | Avoid repeated equivalent URLs and repeated copies of the same content |
| Scheduling | Prioritize useful pages and revisit according to freshness needs |
| Crawl-trap limits | Put bounds on paths or repeated URL patterns, such as endless calendar pages |

The slides illustrate DNS using a 32-bit IPv4 address. DNS can also return IPv6 addresses. A host’s `robots.txt` expresses crawler rules. Site access control is handled separately through mechanisms such as authentication. Indexing and link-following directives can also appear in fetched content. [Robots Exclusion Protocol, RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)

**Walk through a small example.** A permitted university home page links to Admissions and Library. Resolve relative links against the current page, skip already seen URLs, and queue the remaining links. Send the parsed home-page text to indexing. The supplied Khmer walkthrough shows these steps interactively.
