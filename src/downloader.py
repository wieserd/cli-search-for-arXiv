import requests
import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOWNLOAD_DIR = os.path.join(BASE_DIR, "data", "downloads")
REQUEST_TIMEOUT = 30

def _sanitize_filename(title):
    """
    Sanitizes a string to be used as a valid filename.
    Removes or replaces characters that are not allowed in filenames.
    """
    # Replace invalid characters and newlines with an underscore
    sanitized_title = re.sub(r'[\\/:*?"<>|\n\r]', '_', title)
    # Strip trailing dots and spaces for cross-platform safety
    sanitized_title = sanitized_title.strip(" .")
    # Limit to 180 characters to leave room for paper_id prefix and .pdf
    return sanitized_title[:180]

def download_pdf(pdf_url, paper_id, paper_title, force=False):
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    # Include paper_id to prevent filename collisions
    safe_id = _sanitize_filename(paper_id)
    sanitized_title = _sanitize_filename(paper_title)
    filename = os.path.join(DOWNLOAD_DIR, f"{safe_id}_{sanitized_title}.pdf")

    if not force and os.path.exists(filename):
        print(f"Skipping existing file '{filename}'")
        return filename
    
    try:
        response = requests.get(pdf_url, stream=True, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()  # Raise an exception for HTTP errors
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Downloaded '{filename}'")
        return filename
    except requests.exceptions.RequestException as e:
        print(f"Error downloading PDF: {e}")
        return None