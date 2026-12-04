from test_base import TestBase


class TestProblemEX5(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("1 2", "3")

    def test_case_2(self):
        self.check("100 99", "199")
