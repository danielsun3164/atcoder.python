from test_base import TestBase


class TestProblemEX21(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("3 6", "5")

    def test_case_2(self):
        self.check("10 12", "6")
