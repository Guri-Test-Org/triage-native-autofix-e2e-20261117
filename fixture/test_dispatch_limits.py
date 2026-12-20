"""Verify per-worker retry budgets independently of timeout changes."""
import json
import unittest
from pathlib import Path


class DispatchLimits(unittest.TestCase):
    def test_worker_attempts(self):
        settings = json.loads(Path(__file__).with_name("dispatch_limits.json").read_text(encoding="utf-8"))
        attempts = {"imports": 2, "webhooks": 3, "backups": 4, "reports": 5, "exports": 6}
        for name, expected in attempts.items():
            with self.subTest(worker=name):
                options = settings[name]["options"]
                self.assertEqual(options["max_attempts"], expected)
                self.assertGreater(options["timeout_seconds"], 0)
