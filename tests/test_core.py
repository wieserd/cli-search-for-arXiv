import json
import os
import tempfile
import unittest
from unittest.mock import MagicMock, patch

from src import arxiv_api, downloader, library_manager


class TestArxivApi(unittest.TestCase):
    def test_extract_keywords_filters_stopwords_and_caps(self):
        paper = {
            "title": "Quantum Computing with Superconducting Qubits",
            "summary": (
                "In this paper we present a new study of quantum qubits and superconducting "
                "circuits. The quantum circuits show high fidelity results for quantum computing."
            ),
            "categories": ["quant-ph"],
        }
        result = arxiv_api._extract_keywords(paper, max_keywords=4)
        terms = result.split(" OR ")
        self.assertLessEqual(len(terms), 4)
        self.assertIn("quantum", terms)
        self.assertNotIn("the", terms)
        self.assertNotIn("paper", terms)

    def test_extract_keywords_falls_back_to_categories(self):
        paper = {"title": "The and for", "summary": "is a", "categories": ["cs.AI"]}
        self.assertEqual(arxiv_api._extract_keywords(paper), "cs.AI")

    def test_search_arxiv_requires_parameter(self):
        with self.assertRaises(ValueError):
            arxiv_api.search_arxiv()

    @patch("src.arxiv_api.requests.get")
    def test_search_arxiv_id_list_with_dates_does_not_crash(self, mock_get):
        mock_response = MagicMock()
        mock_response.content = b"""<?xml version="1.0" encoding="UTF-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry>
            <id>http://arxiv.org/abs/2301.00001v1</id>
            <title>Test Paper</title>
            <published>2023-01-01T00:00:00Z</published>
            <summary>Summary text</summary>
            <author><name>Jane Doe</name></author>
            <link href="http://arxiv.org/pdf/2301.00001v1" type="application/pdf"/>
            <category term="cs.LG"/>
          </entry>
        </feed>"""
        mock_get.return_value = mock_response

        papers = arxiv_api.search_arxiv(
            id_list="2301.00001", start_date="2023-01-01", end_date="2023-12-31"
        )
        self.assertEqual(len(papers), 1)
        self.assertEqual(papers[0]["id"], "2301.00001v1")
        self.assertEqual(papers[0]["pdf_url"], "http://arxiv.org/pdf/2301.00001v1")
        _, kwargs = mock_get.call_args
        self.assertEqual(kwargs["timeout"], arxiv_api.REQUEST_TIMEOUT)
        self.assertTrue(arxiv_api.ARXIV_API_URL.startswith("https://"))

    @patch("src.arxiv_api.requests.get")
    def test_search_arxiv_single_start_date_and_category(self, mock_get):
        mock_response = MagicMock()
        mock_response.content = b'<?xml version="1.0" encoding="UTF-8"?><feed xmlns="http://www.w3.org/2005/Atom"></feed>'
        mock_get.return_value = mock_response

        arxiv_api.search_arxiv(category="cs.LG", start_date="2024-01-01", sort_by="submittedDate")
        _, kwargs = mock_get.call_args
        self.assertIn("cat:cs.LG", kwargs["params"]["search_query"])
        self.assertIn("submittedDate:[20240101000000 TO ", kwargs["params"]["search_query"])
        self.assertEqual(kwargs["params"]["sortBy"], "submittedDate")


class TestDownloader(unittest.TestCase):
    def test_sanitize_filename_removes_invalid_and_trailing(self):
        self.assertEqual(downloader._sanitize_filename('A/B:C*D? "E" ... '), "A_B_C_D_ _E_")

    @patch("src.downloader.requests.get")
    def test_download_pdf_includes_paper_id(self, mock_get):
        mock_response = MagicMock()
        mock_response.iter_content.return_value = [b"%PDF-1.4"]
        mock_get.return_value = mock_response

        with tempfile.TemporaryDirectory() as tmpdir:
            with patch.object(downloader, "DOWNLOAD_DIR", tmpdir):
                path = downloader.download_pdf(
                    "https://arxiv.org/pdf/2301.00001", "2301.00001v1", "My Paper: Title"
                )
                self.assertIsNotNone(path)
                self.assertTrue(os.path.exists(path))
                self.assertIn("2301.00001v1_", os.path.basename(path))

                # Calling again with force=False should skip the HTTP call
                mock_get.reset_mock()
                skipped = downloader.download_pdf(
                    "https://arxiv.org/pdf/2301.00001", "2301.00001v1", "My Paper: Title"
                )
                self.assertEqual(skipped, path)
                mock_get.assert_not_called()


class TestLibraryManager(unittest.TestCase):
    def test_load_library_handles_corrupt_json(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            lib_file = os.path.join(tmpdir, "library.json")
            with open(lib_file, "w", encoding="utf-8") as f:
                f.write("{invalid json")
            with patch.object(library_manager, "LIBRARY_FILE", lib_file):
                self.assertEqual(library_manager.load_library(), [])

    def test_save_library_creates_missing_directory(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            lib_file = os.path.join(tmpdir, "nested", "library.json")
            sample = [{"id": "1", "title": "Paper"}]
            with patch.object(library_manager, "LIBRARY_FILE", lib_file):
                library_manager.save_library(sample)
                with open(lib_file, "r", encoding="utf-8") as f:
                    self.assertEqual(json.load(f), sample)

    def test_filter_and_sort_library(self):
        papers = [
            {
                "id": "1",
                "title": "Beta Paper",
                "authors": ["Zoe"],
                "published": "2022-01-01T00:00:00Z",
                "summary": "quantum optics",
            },
            {
                "id": "2",
                "title": "Alpha Paper",
                "authors": ["Alice"],
                "published": "2024-01-01T00:00:00Z",
                "summary": "deep learning",
            },
        ]
        filtered = library_manager.filter_library(papers, "quantum")
        self.assertEqual([p["id"] for p in filtered], ["1"])
        by_title = library_manager.sort_library(papers, "title", "asc")
        self.assertEqual([p["id"] for p in by_title], ["2", "1"])

    def test_export_library_to_bibtex(self):
        papers = [
            {
                "id": "2301.00001v1",
                "title": "Sample Paper",
                "authors": ["Alice", "Bob"],
                "published": "2023-05-01T00:00:00Z",
                "pdf_url": "https://arxiv.org/pdf/2301.00001v1",
            }
        ]
        bibtex = library_manager.export_library_to_bibtex(papers)
        self.assertIn("@article{2301_00001v1,", bibtex)
        self.assertIn("author={Alice and Bob}", bibtex)
        self.assertIn("year={2023}", bibtex)


if __name__ == "__main__":
    unittest.main()
