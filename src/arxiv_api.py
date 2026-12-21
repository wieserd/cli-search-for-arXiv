import re
from collections import Counter
import requests
import feedparser
from datetime import datetime

ARXIV_API_URL = "https://export.arxiv.org/api/query"
REQUEST_TIMEOUT = 30

_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "are", "was", "were",
    "have", "has", "had", "not", "but", "can", "will", "which", "their", "they",
    "been", "into", "more", "than", "then", "also", "such", "some", "these",
    "those", "when", "where", "while", "what", "who", "how", "why", "its", "our",
    "using", "used", "use", "based", "show", "shows", "shown", "paper", "study",
    "results", "result", "method", "methods", "approach", "approaches", "model",
    "models", "new", "present", "presents", "propose", "proposed", "provide",
    "provides", "however", "between", "about", "over", "under", "both", "each",
    "well", "through", "during", "after", "before", "one", "two", "three",
    "many", "most", "much", "other", "all", "any", "only", "very", "may",
    "could", "would", "should", "within", "without", "across", "given", "first",
    "second", "high", "low", "large", "small",
}

def search_arxiv(
    query=None,
    author=None,
    title=None,
    id_list=None,
    max_results=10,
    start_date=None,
    end_date=None,
    start=0,
    category=None,
    sort_by="relevance",
    sort_order="descending",
):
    if id_list:
        params = {
            "id_list": ",".join(id_list) if isinstance(id_list, list) else id_list,
            "max_results": max_results,
            "start": start
        }
    else:
        search_parts = []
        if query:
            search_parts.append(query)
        if author:
            search_parts.append(f"au:{author}")
        if title:
            search_parts.append(f"ti:{title}")
        if category:
            search_parts.append(f"cat:{category}")

        if not search_parts:
            raise ValueError("At least one search parameter (query, author, title, category, or id_list) must be provided.")

        combined_query = " AND ".join(search_parts)

        params = {
            "search_query": combined_query,
            "max_results": max_results,
            "sortBy": sort_by,
            "sortOrder": sort_order,
            "start": start
        }

    # Add date range to query if provided (only applies to search_query, not id_list)
    if not id_list and (start_date or end_date):
        try:
            start_arxiv_format = (
                datetime.strptime(start_date, "%Y-%m-%d").strftime("%Y%m%d000000")
                if start_date else "19000101000000"
            )
            end_arxiv_format = (
                datetime.strptime(end_date, "%Y-%m-%d").strftime("%Y%m%d235959")
                if end_date else datetime.utcnow().strftime("%Y%m%d235959")
            )

            # Combine original query with date range
            params["search_query"] = f"{combined_query} AND submittedDate:[{start_arxiv_format} TO {end_arxiv_format}]"
        except ValueError:
            print("Warning: Invalid date format. Date range filter will be ignored.")

    response = requests.get(ARXIV_API_URL, params=params, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()  # Raise an exception for HTTP errors
    feed = feedparser.parse(response.content)
    
    papers = []
    for entry in feed.entries:
        pdf_url = None
        for link in entry.links:
            if link.get("type") == "application/pdf":
                pdf_url = link.get("href")
                break

        papers.append({
            "id": entry.id.split("/")[-1],
            "title": entry.title,
            "authors": [author.name for author in entry.authors],
            "published": entry.published,
            "summary": entry.summary,
            "pdf_url": pdf_url,
            "categories": [tag.term for tag in entry.tags]
        })
    return papers

def _extract_keywords(paper, max_keywords=10):
    # Combine relevant fields
    text_to_process = f"{paper.get('title', '')} {paper.get('summary', '')}"
    # Extract alphanumeric tokens, lowercase, strip punctuation
    raw_words = re.findall(r"[a-zA-Z]{3,}", text_to_process.lower())
    filtered = [w for w in raw_words if w not in _STOPWORDS]

    # Pick the most frequent meaningful terms
    top_words = [word for word, _ in Counter(filtered).most_common(max_keywords)]
    if not top_words:
        # Fallback to categories if no keywords extracted
        top_words = list(paper.get("categories", []))

    return " OR ".join(top_words)