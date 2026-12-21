import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIBRARY_FILE = os.path.join(BASE_DIR, "data", "library.json")

def load_library():
    if os.path.exists(LIBRARY_FILE):
        try:
            with open(LIBRARY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            print(f"Warning: Could not read library file ({e}). Starting with empty library.")
            return []
    return []

def save_library(library):
    os.makedirs(os.path.dirname(LIBRARY_FILE), exist_ok=True)
    with open(LIBRARY_FILE, 'w', encoding='utf-8') as f:
        json.dump(library, f, indent=4)

def add_paper_to_library(paper, library):
    # Check if paper already exists in library
    if any(p['id'] == paper['id'] for p in library):
        print("Paper already in your library.")
        return False
    library.append(paper)
    save_library(library)
    print("Paper added to your library.")
    return True

def remove_paper_from_library(paper_id, library):
    initial_len = len(library)
    library[:] = [p for p in library if p['id'] != paper_id]
    if len(library) < initial_len:
        save_library(library)
        print("Paper removed from your library.")
        return True
    print("Paper not found in your library.")
    return False

def filter_library(library, keyword):
    if not keyword:
        return library
    keyword_lower = keyword.lower()
    filtered_papers = []
    for paper in library:
        if (keyword_lower in paper['title'].lower() or
            any(keyword_lower in author.lower() for author in paper['authors']) or
            keyword_lower in paper['summary'].lower()):
            filtered_papers.append(paper)
    return filtered_papers

def sort_library(library, sort_by, order):
    if not library:
        return []

    if sort_by == 'published':
        # Sort by date, converting string to datetime object for proper comparison
        return sorted(library, key=lambda x: datetime.strptime(x['published'], "%Y-%m-%dT%H:%M:%SZ"), reverse=(order == 'desc'))
    elif sort_by == 'title':
        return sorted(library, key=lambda x: x['title'].lower(), reverse=(order == 'desc'))
    elif sort_by == 'authors':
        # Sort by the first author's name
        return sorted(library, key=lambda x: x['authors'][0].lower() if x['authors'] else '', reverse=(order == 'desc'))
    else:
        print(f"Warning: Unknown sort key '{sort_by}'. No sorting applied.")
        return library

def export_library_to_bibtex(library):
    """Formats a list of paper dicts as BibTeX entries."""
    entries = []
    for paper in library:
        paper_id = paper.get("id", "unknown")
        key = paper_id.replace(".", "_").replace("/", "_")
        authors = " and ".join(paper.get("authors", []))
        title = paper.get("title", "").replace("\n", " ").strip()
        year = paper.get("published", "")[:4]
        pdf_url = paper.get("pdf_url", "")
        entry = (
            f"@article{{{key},\n"
            f"  title={{{title}}},\n"
            f"  author={{{authors}}},\n"
            f"  year={{{year}}},\n"
            f"  eprint={{{paper_id}}},\n"
            f"  archivePrefix={{arXiv}},\n"
            f"  url={{{pdf_url}}}\n"
            f"}}"
        )
        entries.append(entry)
    return "\n\n".join(entries)
