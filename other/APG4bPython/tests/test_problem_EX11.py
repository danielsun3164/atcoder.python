from test_base import TestBase


class TestProblemEX11(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("1+1+1-1", "2")

    def test_case_2(self):
        self.check("1-1-1-1-1-1", "-4")

    def test_case_3(self):
        self.check("1", "1")

    def test_case_4(self):
        self.check("1-1-1+1+1+1+1-1+1-1+1-1+1", "3")
