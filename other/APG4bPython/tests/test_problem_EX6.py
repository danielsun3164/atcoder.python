from test_base import TestBase


class TestProblemEX6(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("1 + 2", "3")

    def test_case_2(self):
        self.check("5 - 3", "2")

    def test_case_3(self):
        self.check("10 * 20", "200")

    def test_case_4(self):
        self.check("10 / 3", "3")

    def test_case_5(self):
        self.check("100 / 0", "error")

    def test_case_6(self):
        self.check("25 ? 31", "error")

    def test_case_7(self):
        self.check("0 + 0", "0")
