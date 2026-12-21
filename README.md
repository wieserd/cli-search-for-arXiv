* This is a personal project by [Daniel Wieser](https://www.DanielWieser.com).
* This software is *not* affiliated with arXiv or Cornell University.

![arXiv CLI Search Logo](images/logo.png)

# arXiv CLI Search

![CI](https://github.com/wieserd/cli-search-for-arXiv/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Ruff](https://img.shields.io/badge/code%20style-ruff-000000)
![Stars](https://img.shields.io/github/stars/wieserd/cli-search-for-arXiv?style=social)

`arxiv_cli_search` is a Python-based command-line interface (CLI) tool designed to help researchers and enthusiasts search for academic papers on arXiv, manage a personal library of interesting articles, and bulk download PDFs.

## Features

* **Modular Architecture:** Dedicated modules for API interaction, library management, downloading, and display utilities.
* **Interactive Menu:** A user-friendly, menu-driven interface for seamless navigation.
* **Consistent Exit Option:** Exit gracefully from any menu by typing `exit` or `exit arxiv searcher`.
* **Enhanced Visuals:** Custom colored ASCII art arXiv logo at startup and loading indicators powered by `rich`.
* **Paper Search:** Search arXiv by keywords, author, or title with optional date range filtering.
* **"I'm Feeling Lucky" Option:** Discover random papers from popular arXiv categories with a single command.
* **Expand Functionality:** Find related articles based on a paper's top extracted keywords.
* **Personal Library:** Save, view, filter (title, authors, summary), sort (published, title, authors), and remove papers locally.
* **PDF & Bulk Download:** Download individual or bulk PDFs with a 3-second delay between downloads to respect arXiv guidelines.
* **Detailed Paper View:** Display comprehensive details including abstract and PDF URL.
* **AI & Script Friendly:** Non-interactive CLI flags with `--json` output and `--download-id` let scripts and AI agents search and download papers without menus.

## Documentation

* [Installation](README/installation.md)
* [Usage](README/usage.md)
* [Architecture & Data Storage](README/architecture.md)

## Disclaimer

* This project is not endorsed by arXiv or its associates.
* Thank you to arXiv for use of its open access interoperability.

## License

This project is open-source and available under the [MIT License](LICENSE.md).
