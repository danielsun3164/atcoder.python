from test_base import TestBase


class TestProblemEX14(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("5 3 3 1 4", "YES")

    def test_case_2(self):
        self.check("1 1 2 3 4", "YES")

    def test_case_3(self):
        self.check("1 2 1 2 1", "NO")

    def test_case_4(self):
        self.check("100 100 100 100 100", "YES")
