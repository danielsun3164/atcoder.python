from test_base import TestBase


class TestProblemEX20(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("5\n" + "1 4 4 2 3", "4 2")

    def test_case_2(self):
        self.check("6\n" + "3 2 3 1 3 2", "3 3")

    def test_case_3(self):
        self.check("1\n" + "1000000000", "1000000000 1")
