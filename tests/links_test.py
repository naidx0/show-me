"""Exercise the same formatter the CLI uses without network access."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

path = Path(__file__).resolve().parents[1] / "plugins/im-stupid/skills/im-stupid/scripts/pr_links.py"
spec = importlib.util.spec_from_file_location("pr_links", path)
links = importlib.util.module_from_spec(spec)
spec.loader.exec_module(links)


class ProofLinks(unittest.TestCase):
    def setUp(self):
        self.sha = "a" * 40
        self.url = "https://github.com/sample/tools/pull/4"
        self.job_url = "https://github.com/sample/tools/actions/runs/12/job/34"
        self.pr = dict(url=self.url, headRefOid=self.sha, state="OPEN",
                       statusCheckRollup=[dict(detailsUrl=self.job_url, name="test")])
        self.job = dict(head_sha=self.sha, html_url=self.job_url, name="test",
                        status="completed", conclusion="success")

    def render(self, **options):
        with patch.object(links, "gh", side_effect=[self.job, "first\nsecond\n"]):
            return links.render(self.pr, **options)

    def test_complete(self):
        result = self.render(job="test", source="a b/test.py:1-2")
        self.assertIn("PR #4", result)
        self.assertIn("success", result)
        self.assertIn(self.job_url, result)
        self.assertIn(f"/blob/{self.sha}/a%20b/test.py#L1-L2", result)

    def test_rejects_stale_job_or_source(self):
        self.job["head_sha"] = "b" * 40
        with self.assertRaises(ValueError):
            self.render(job="test")
        with patch.object(links, "gh", return_value="first\n"):
            with self.assertRaises(ValueError):
                links.render(self.pr, source="file:2")

    def test_wrong_job(self):
        self.pr["statusCheckRollup"][0]["detailsUrl"] += "?private=omit"
        with self.assertRaises(ValueError):
            self.render(job="test")
        with self.assertRaises(ValueError):
            self.render(job="missing")

    def test_failed_and_pending(self):
        for state, conclusion in [("completed", "failure"), ("in_progress", None)]:
            self.job.update(status=state, conclusion=conclusion)
            result = self.render(job="test")
            self.assertIn(conclusion or state, result)
            self.assertNotIn("success", result)

    def test_no_claim_when_no_job(self):
        self.pr["statusCheckRollup"] = []
        result = links.render(self.pr)
        self.assertIn(self.url, result)
        self.assertNotIn("success", result)
        self.assertNotIn("actions/runs", result)

    def test_draft_and_local_revision(self):
        self.pr["isDraft"] = True
        self.assertIn("draft", links.render(self.pr, expected=self.sha))
        with self.assertRaises(ValueError):
            links.render(self.pr, expected="b" * 40)

    def test_unsafe_path_or_repo(self):
        with self.assertRaises(ValueError):
            self.render(source="../local:1")
        self.pr["url"] += "?private=omit"
        with self.assertRaises(ValueError):
            self.render()


if __name__ == "__main__":
    unittest.main()
