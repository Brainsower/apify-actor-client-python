import json
import unittest

import run_actor


class BuildRequestTest(unittest.TestCase):
    def test_url_headers_and_body(self):
        req = run_actor.build_request("brainsower~rss-atom-monitor", {"feeds": ["https://example.com/feed"]}, "t0k", 0.5)
        self.assertEqual(req.get_method(), "POST")
        self.assertTrue(req.full_url.startswith(
            "https://api.apify.com/v2/acts/brainsower~rss-atom-monitor/run-sync-get-dataset-items?"))
        self.assertIn("maxTotalChargeUsd=0.5", req.full_url)
        self.assertNotIn("t0k", req.full_url)  # token goes in the header, never in the URL
        self.assertEqual(req.get_header("Authorization"), "Bearer t0k")
        self.assertEqual(json.loads(req.data), {"feeds": ["https://example.com/feed"]})

    def test_missing_token(self):
        import os
        os.environ.pop("APIFY_TOKEN", None)
        self.assertEqual(run_actor.main(["brainsower~hacker-news-watch", "{}"]), 2)

    def test_dry_run_needs_no_token(self):
        self.assertEqual(run_actor.main(["brainsower~hacker-news-watch", '{"lists":["show"]}', "--dry-run"]), 0)


if __name__ == "__main__":
    unittest.main()
