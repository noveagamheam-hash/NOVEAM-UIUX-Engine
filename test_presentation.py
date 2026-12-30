"""Dependency-free checks for the workspace presentation contract."""
import unittest
from nux.responsive import get_layout
from nux.themes import get_theme


class PresentationTests(unittest.TestCase):
    def test_responsive_card_columns_and_targets(self):
        for device, columns in [("mobile", 1), ("tablet", 2), ("desktop", 3)]:
            result = get_layout(device)
            self.assertEqual(result["layout"]["card_columns"], columns)
            self.assertEqual(result["interaction"]["minimum_target"], 44)
            self.assertEqual(result["directory"]["page_size"], 24)

    def test_fallbacks_and_no_shared_mutation(self):
        self.assertEqual(get_layout("unknown")["device"], "desktop")
        result = get_layout()
        result["layout"]["columns"] = 99
        self.assertEqual(get_layout()["layout"]["columns"], 3)
        result = get_theme("unknown")
        self.assertEqual(result["name"], "light")
        result["tokens"]["primary"] = "changed"
        self.assertEqual(get_theme()["tokens"]["primary"], "#384fc1")
        self.assertEqual(get_theme("dark")["tokens"]["background"], "#101827")


if __name__ == "__main__":
    unittest.main()
