import argparse
from src.cli.main import main_menu, ExitProgram, perform_cli_search, perform_cli_download

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="arXiv CLI Search Tool")
    parser.add_argument("--query", type=str, help="Search query for papers.")
    parser.add_argument("--author", type=str, help="Author name to search for.")
    parser.add_argument("--title", type=str, help="Title keyword to search for.")
    parser.add_argument("--category", type=str, help="arXiv category filter (e.g., cs.LG).")
    parser.add_argument("--sort-by", type=str, default="relevance", choices=["relevance", "submittedDate", "lastUpdatedDate"], help="Sort criterion.")
    parser.add_argument("--sort-order", type=str, default="descending", choices=["ascending", "descending"], help="Sort order.")
    parser.add_argument("--start-date", type=str, help="Start date for search (YYYY-MM-DD).")
    parser.add_argument("--end-date", type=str, help="End date for search (YYYY-MM-DD).")
    parser.add_argument("--max-results", type=int, default=10, help="Maximum number of search results (default: 10).")
    parser.add_argument("--json", action="store_true", help="Output CLI search results as JSON.")
    parser.add_argument("--download-id", type=str, help="arXiv ID of the paper to download directly.")

    args = parser.parse_args()

    if args.download_id:
        try:
            perform_cli_download(args.download_id)
        except ExitProgram:
            pass # Program exits gracefully
    elif args.query or args.author or args.title or args.category:
        # If any search argument is provided, perform CLI search
        try:
            perform_cli_search(
                args.query,
                args.author,
                args.title,
                args.start_date,
                args.end_date,
                max_results=args.max_results,
                as_json=args.json,
                category=args.category,
                sort_by=args.sort_by,
                sort_order=args.sort_order,
            )
        except ExitProgram:
            pass # Program exits gracefully
    else:
        # Otherwise, run the interactive main menu
        try:
            main_menu()
        except ExitProgram:
            pass # Program exits gracefully
