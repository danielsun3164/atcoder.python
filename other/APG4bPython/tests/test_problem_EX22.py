from test_base import TestBase


class TestProblemEX22(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("3\n" + "5 2\n" + "2 7\n" + "4 1", "4 1\n" + "5 2\n" + "2 7")

    def test_case_2(self):
        self.check(
            "5\n" + "1 2\n" + "3 4\n" + "5 6\n" + "7 8\n" + "9 10",
            "1 2\n" + "3 4\n" + "5 6\n" + "7 8\n" + "9 10",
        )
