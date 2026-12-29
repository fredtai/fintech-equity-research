import json
from pathlib import Path
import unittest
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "mcp-server"))
import reported


class Delivery(unittest.TestCase):
    def test_report_host_rejected_before_request(self):
        with patch.object(reported.requests, "get") as get:
            for url in ("https://example.org/", reported.APPLE_URL + "?q=abc"):
                with self.assertRaises(ValueError):
                    reported.download(url)
            get.assert_not_called()

    def test_offline_manifest(self):
        config = json.loads((ROOT / ".mcp.json").read_text())
        self.assertEqual(config["mcpServers"]["fintech-equity-data"]["args"],
                         ["mcp-server/server.py"])
        text = (ROOT / "docs/copilot.md").read_text()
        self.assertIn("\nallowed-tools: Read\n", text)
        self.assertNotIn("mcp__", text)
        self.assertNotIn("://", text)
        self.assertIn("Signal Block", text)
        self.assertEqual(len(json.loads(text.strip().splitlines()[-1])["rows"]), 4)

    def test_inventory(self):
        doc = (ROOT / "LICENSES.md").read_text()
        for name in ("securities.csv", "us_tickers.json", "fiscal_calendar.json"):
            self.assertIn(name, doc)
        for line in (ROOT / "requirements.txt").read_text().splitlines():
            self.assertIn("[" + line.split(">")[0].lower() + "]", doc.lower())
