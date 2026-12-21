# Improvements Roadmap

This document tracks completed fixes and planned improvements for `cli-search-for-arXiv`.

---

## Completed

### Bugs & Reliability
- Implemented missing `feeling_lucky_menu()` for option `3` ("I'm Feeling Lucky") in `src/cli/main.py`.
- Fixed control-flow fallthrough on `e` / `expand` by wrapping numeric parsing in `else:` in `src/cli/main.py`.
- Guarded date range filtering against `id_list` (`UnboundLocalError`) and added single-date filter support in `src/arxiv_api.py`.
- Switched arXiv API URL from `http://` to `https://` and added `REQUEST_TIMEOUT = 30` to HTTP requests in `src/arxiv_api.py` and `src/downloader.py`.
- Switched `link.type` / `link.href` to `link.get("type")` / `link.get("href")` in `src/arxiv_api.py`.
- Added `os.makedirs(..., exist_ok=True)` in `save_library()` and corrupt JSON fallback handling in `load_library()` (`src/library_manager.py`).
- Prefixed downloaded PDF filenames with `paper_id` and stripped trailing dots/spaces in `src/downloader.py`.
- Improved `_extract_keywords()` to strip punctuation, remove stopwords, cap at top 10 terms, and fall back to categories.

### Architecture, Tooling & Docs
- Deduplicated the search/expand browse menu loop into `_browse_papers_menu()` in `src/cli/main.py`.
- Resolved `data/library.json` and `data/downloads` paths relative to the repo root using `__file__`.
- Removed unused imports in `src/cli/main.py` and `src/display_utils/__init__.py`.
- Changed `LoadingAnimation` from `screen=True` to `screen=False` in `src/display_utils/__init__.py`.
- Added `--max-results` and `--json` export flags in `run.py`.
- Added `pyproject.toml` with project metadata, `ruff`, and `pytest` configuration.
- Added unit tests in `tests/test_core.py` (9 tests covering `arxiv_api`, `downloader`, and `library_manager`).
- Split documentation into `README/` (`installation.md`, `usage.md`, `architecture.md`) linked from the root `README.md`.

---

## Planned Functionalities

### 1. Search & Discovery
- **Pagination:** Navigate through results with `n` / `p` (next/previous page) using the `start` offset in `search_arxiv()`.
- **Category & Sort Filters:** Add `--category` (e.g., `cs.LG`), `--sort-by` (`relevance`, `submittedDate`, `lastUpdatedDate`), and `--sort-order` (`ascending`, `descending`).
- **Saved Searches / Presets:** Save named queries locally and re-run them from the interactive menu or CLI.

### 2. Library Management
- **Tags & Notes:** Add personal tags and short notes to papers in `data/library.json`, with filtering by tag.
- **Reading Status:** Track `unread`, `reading`, `read`, or `starred` status per paper.
- **Bibliography Export:** Export the library or search results to BibTeX (`.bib`), CSV, or Markdown.
- **Version Update Checks:** Check whether saved papers have newer arXiv versions (`v2`, `v3`, etc.).

### 3. Reading & Automation
- **Open in Browser / PDF Viewer:** Add an `o` action to open the abstract page, PDF URL, or locally downloaded PDF.
- **Skip Already-Downloaded PDFs:** Avoid re-downloading files that already exist locally (with an optional `--force` flag).
- **Rich Table View:** Add a compact `rich` table layout for search results and library views.
- **Markdown Reading Notes:** Generate per-paper Markdown notes containing title, authors, abstract, categories, and links.

### 4. Developer Experience
- **Installable CLI Entrypoint:** Add `[project.scripts]` in `pyproject.toml` so users can run `arxiv-search` from any directory.
- **GitHub Actions CI:** Run `ruff` and unit tests automatically on every push and pull request.
- **Expanded Test Coverage:** Add CLI interaction tests (mocking `input` and `print`) and tests for single-date filtering and `--json` output.
