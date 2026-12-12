import os
import sqlite3
import unittest
from unittest.mock import patch
from lab import build,ask,visible,rrf,rank,cosine
from tickets import clean,report
from claims import decide
from evaluate import run

class Lab(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        build(self.db)

    def test_quality(self):
        good,bad=clean("data/tickets.csv")
        self.assertEqual(list(bad),[8,9,10])
        self.assertEqual(report(good)["urgent"],2)

    def test_rrf(self):
        scores=rrf(["B","B","A"],["A","B"])
        self.assertEqual(rank(scores),["A","B"])
        self.assertEqual(scores["A"],1/61+1/62)
        self.assertFalse(rrf([],[]))
        self.assertEqual(cosine([0],[2]),0)

    def test_revoke(self):
        self.assertEqual(ask(self.db,"mei","补贴")["source"],"A02.1")
        self.db.execute("UPDATE users SET role='staff' WHERE name='mei'")
        self.assertIsNone(ask(self.db,"mei","补贴")["source"])
        self.assertNotIn("A02.1",visible(self.db,"mei"))

    def test_scope(self):
        self.assertTrue(all(k.startswith("A") for k in visible(self.db,"lin")))
        self.assertNotIn("A00.1",visible(self.db,"lin"))
        self.assertFalse(visible(self.db,"ghost"))

    def test_boundary(self):
        self.assertEqual(decide("1000",{"threshold":"1000"}),"review")
        self.assertEqual(decide("3",None),"refer")
        self.assertEqual(decide("500",{"threshold":"500"}),"review")

    def test_delete_restore(self):
        backup=sqlite3.connect(":memory:")
        self.db.backup(backup)
        self.db.execute("DELETE FROM docs WHERE id='A04'")
        self.db.commit()
        self.assertIsNone(ask(self.db,"lin","年假")["source"])
        backup.backup(self.db)
        self.assertEqual(ask(self.db,"lin","年假")["source"],"A04.1")

    def test_gold(self):
        self.assertTrue(run())

    @patch.dict(os.environ,LAB_TOKEN="test-only")
    def test_http(self):
        try:
            from fastapi.testclient import TestClient
        except ImportError:
            self.skipTest("安装 requirements.txt 后再运行接口测试")
        from api import app
        c=TestClient(app)
        self.assertEqual(c.get("/ask?q=x").status_code,401)
        res=c.get("/ask",params={"q":"补贴","user":"mei"},headers={"Authorization":"Bearer test-only"})
        self.assertIsNone(res.json()["source"])
