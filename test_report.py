"""Check the public aggregate files without opening source records."""
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree


class Report(unittest.TestCase):
    def test_aggregate_consistency(self):
        root = Path(__file__).parent
        report = json.loads((root / "results.json").read_text())
        self.assertTrue(ElementTree.parse(root / "figure.svg").getroot().tag.endswith("}svg"))
        details = json.loads((root / "diagnostics.json").read_text())
        for model, rows in details.items():
            self.assertEqual(len(rows), 20)
            for field in ("contacts", "captured"):
                values = [row[field] for row in rows]
                self.assertEqual(values, sorted(values))
            self.assertEqual(rows[-1]["captured"], report["subscribers"])
            self.assertEqual(rows[3], {"contacts": report["budget"],
                                       "captured": report[model]["captured"]})
