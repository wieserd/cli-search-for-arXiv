# Usage

Run `run.py` from the project's root directory. The tool supports both an interactive menu and direct command-line searches/downloads.

## Interactive Mode

```bash
python run.py
```

The main menu presents:

```text
--- arXiv CLI Search ---
1. Search Papers
2. View Library
3. I'm Feeling Lucky
4. Play Theme
5. Exit arXiv Searcher
Enter your choice:
```

You can interact using the number or keyword (e.g., `1` or `search`, `2` or `library`, `3` or `lucky`, `4` or `play theme`, `5` or `exit` or `exit arxiv searcher`).

## Command-Line Search Mode

```bash
python run.py [--query "your search terms"] [--author "Author Name"] [--title "Paper Title Keywords"] [--category "cs.LG"] [--start-date YYYY-MM-DD] [--end-date YYYY-MM-DD] [--max-results 10] [--sort-by relevance|submittedDate|lastUpdatedDate] [--sort-order ascending|descending] [--json]
```

Use `--json` for machine-readable output (ideal for scripts and AI agents — skips the ASCII logo and loading spinner).

**Examples:**

* Search for "quantum computing":
  ```bash
  python run.py --query "quantum computing"
  ```
* Search for papers by "John Doe":
  ```bash
  python run.py --author "John Doe"
  ```
* Search by title and date range:
  ```bash
  python run.py --title "machine learning" --start-date 2023-01-01 --end-date 2024-12-31
  ```
* Combine a general query with an author:
  ```bash
  python run.py --query "neural networks" --author "Geoffrey Hinton"
  ```
* Return structured JSON for scripts or AI agents:
  ```bash
  python run.py --query "transformers" --category cs.CL --max-results 5 --sort-by submittedDate --json
  ```

After executing a command-line search, results are displayed and the program exits.

## Command-Line Download Mode

```bash
python run.py --download-id "arXiv_ID"
```

Example:

```bash
python run.py --download-id "2301.00001"
```

After the download is complete, the program exits.

## View Library

In the library view, you can:

* Enter a paper number (`1`) to view details and perform actions.
* `filter` (or `2`): Filter displayed papers by a keyword.
* `sort` (or `3`): Sort by `published`, `title`, or `authors` in `asc` or `desc` order.
* `reset` (or `4`): Clear active filters/sorting and show all papers.
* `bulk download` (or `5`): Download all papers currently displayed.
* `b` (or `back`): Return to the main menu.
* `exit` (or `exit arxiv searcher`): Exit the program.

## Paper Actions

After selecting a paper from search results or your library, you can:

* `download` (or `1`): Download the PDF to `data/downloads/`.
* `add to library` / `remove from library` (or `2`): Update `data/library.json`.
* `expand` (or `e`): Find related papers based on the paper's keywords.
* `b` (or `back`): Return to the previous list.
* `exit` (or `exit arxiv searcher`): Exit the program.
