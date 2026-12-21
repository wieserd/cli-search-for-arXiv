# Architecture & Data Storage

## Data Storage

* **`data/library.json`:** Stores your saved papers locally as JSON.
* **`data/downloads/`:** Stores downloaded PDFs named `<paper_id>_<sanitized_title>.pdf`.

## Project Structure

```text
cli-search-for-arXiv/
├── run.py                  # Top-level entry point
├── requirements.txt        # Project dependencies
├── README/                 # Split documentation files
│   ├── README.md           # Project overview & index
│   ├── installation.md     # Setup instructions
│   ├── usage.md            # Interactive and CLI usage
│   └── architecture.md     # Data storage & layout
├── tests/
│   └── test_core.py        # Unit tests
└── src/
    ├── __init__.py
    ├── arxiv_api.py        # arXiv API requests, parsing, keyword extraction
    ├── library_manager.py  # Loading, saving, filtering, sorting the library
    ├── downloader.py       # PDF downloading and filename sanitization
    ├── display_utils/      # Rich formatting, spinner, ASCII logo
    │   ├── __init__.py
    │   └── logo/
    │       └── logo_art.py
    └── cli/
        ├── __init__.py
        └── main.py         # Main CLI logic and user interaction
```
