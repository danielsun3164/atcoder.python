from test_base import TestBase


class TestProblemEX8(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("1\n" + "42 37", "79")

    def test_case_2(self):
        self.check(
            "4\n" + "3 1\n" + "4 1\n" + "5 9\n" + "2 6", "4\n" + "5\n" + "14\n" + "8"
        )
