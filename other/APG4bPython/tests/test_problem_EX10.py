from test_base import TestBase


class TestProblemEX10(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("3\n" + "2 1 4", "0\n" + "1\n" + "2")

    def test_case_2(self):
        self.check("2\n" + "80 70", "5\n" + "5")

    def test_case_3(self):
        self.check("5\n" + "100 100 100 100 100", "0\n" + "0\n" + "0\n" + "0\n" + "0")

    def test_case_4(self):
        self.check(
            "10\n" + "53 21 99 83 75 40 33 62 18 100",
            "5\n"
            + "37\n"
            + "41\n"
            + "25\n"
            + "17\n"
            + "18\n"
            + "25\n"
            + "4\n"
            + "40\n"
            + "42",
        )
