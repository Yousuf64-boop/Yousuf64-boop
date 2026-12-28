import unittest
from unittest.mock import patch
from datetime import timedelta
from xml.etree import ElementTree
import update_projects as api
from generate_stats import render, streak, history
from generate_activity import draw


class Dashboard(unittest.TestCase):
    def test_counts(self):
        repo = dict(name="sample", fork=False, language="Python", stars=3,
                    commits=[[str(api.TODAY),"abcd"],[str(api.SINCE-timedelta(days=1)),"old"]],
                    updated=str(api.TODAY))
        projects = [repo,dict(repo, fork=True, name="fork")]
        events, days = history(projects)
        self.assertEqual(len(events),1)
        self.assertEqual(sum(days),1)
        self.assertEqual(streak([0,1,1,0]),2)
        self.assertEqual(streak([1,0,0]),0)
        self.assertEqual(streak([1,1]),2)
        for name, body in render(projects,4).items():
            if name.endswith(".svg"):
                ElementTree.fromstring(body)
        for light in (True, False):
            ElementTree.fromstring(draw(days,light))

    def test_filter(self):
        repo = dict(name="demo", private=False, visibility="public",owner=dict(login=api.USER),
                    fork=False,pushed_at=str(api.TODAY),language=None,stargazers_count=0)
        with patch.object(api,"get",side_effect=[dict(public_repos=1,followers=3),
                [dict(private=True),repo],[]]):
            projects, followers = api.snapshot()
            self.assertEqual([p["name"] for p in projects], ["demo"])
            self.assertEqual(followers,3)

    def test_api_failure(self):
        with patch.object(api,"get",side_effect=TimeoutError):
            with self.assertRaises(TimeoutError):
                api.snapshot()


if __name__ == "__main__":
    unittest.main()

