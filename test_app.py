import unittest
import app


class TestCases(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(app.decision([503,429]) == ("send",20))

    def test_case_2(self):
        self.assertTrue(app.decision([200,503]) == ("done",0))

    def test_case_3(self):
        self.assertTrue(app.decision([503]*4)[0] == "exhausted")

    def test_case_4(self):
        self.assertTrue(app.decision([400])[0] == "review")

    def test_case_5(self):
        self.assertTrue(app.decision([]) == ("send",0))
