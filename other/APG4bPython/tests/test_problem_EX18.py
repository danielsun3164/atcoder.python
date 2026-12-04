from test_base import TestBase


class TestProblemEX18(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("6\n" + "0 0 1 1 4", "6\n" + "4\n" + "1\n" + "1\n" + "2\n" + "1")

    def test_case_2(self):
        self.check(
            "8\n" + "0 0 1 2 0 3 6",
            "8\n" + "4\n" + "2\n" + "3\n" + "1\n" + "1\n" + "2\n" + "1",
        )
