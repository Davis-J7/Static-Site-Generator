import unittest
from gencontent import extract_title

class TestGenContent(unittest.TestCase):
    def test_extract_title(self):
        markdown = "# Hello"
        self.assertEqual(extract_title(markdown), "Hello")
        
    def test_extract_title_with_extra_hashes(self):
        markdown = "## Not title\n\n# Real title"
        self.assertEqual(extract_title(markdown), "Real title")

    def test_extract_title_error(self):
        markdown = "No title here"
        with self.assertRaises(ValueError):
            extract_title(markdown)

if __name__ == "__main__":
    unittest.main()
