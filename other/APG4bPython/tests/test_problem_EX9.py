from test_base import TestBase


class TestProblemEX9(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("3\n" + "2\n" + "+ 1\n" + "* 3\n" + "/ 2", "1 3\n" + "2 9\n" + "3 4")

    def test_case_2(self):
        self.check("2\n" + "3\n" + "/ 2\n" + "/ 2", "1 1\n" + "2 0")

    def test_case_3(self):
        self.check(
            "4\n" + "3\n" + "+ 1\n" + "/ 0\n" + "* 2\n" + "- 10", "1 4\n" + "error"
        )

    def test_case_4(self):
        self.check(
            "7\n"
            + "10\n"
            + "* 10\n"
            + "* 10\n"
            + "* 10\n"
            + "* 10\n"
            + "* 10\n"
            + "* 10\n"
            + "* 10",
            "1 100\n"
            + "2 1000\n"
            + "3 10000\n"
            + "4 100000\n"
            + "5 1000000\n"
            + "6 10000000\n"
            + "7 100000000",
        )
