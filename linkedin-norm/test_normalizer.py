import unittest
from normalizer import normalize_profile


class TestNormalizer(unittest.TestCase):

    def test_missing_fields(self):
        data = {}
        result = normalize_profile(data)
        self.assertEqual(result["first_name"], "")
        self.assertEqual(result["positions"], [])

    def test_full_name_split(self):
        data = {"full_name": "Ayush Jha"}
        result = normalize_profile(data)
        self.assertEqual(result["first_name"], "Ayush")
        self.assertEqual(result["last_name"], "Jha")

    def test_linkedin_url_build(self):
        data = {"public_identifier": "ayushjha"}
        result = normalize_profile(data)
        self.assertIn("linkedin.com/in/ayushjha", result["linkedin_url"])

    def test_positions_current(self):
        data = {
            "positions": [
                {"title": "Intern", "company_name": "ABC", "date_range": {"end": None}}
            ]
        }
        result = normalize_profile(data)
        self.assertEqual(result["current_role_title"], "Intern")


if __name__ == "__main__":
    unittest.main()