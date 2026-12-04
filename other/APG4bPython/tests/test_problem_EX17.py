from test_base import TestBase


class TestProblemEX10(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("3 2\n" + "1 2\n" + "3 1", "- o x\n" + "x - -\n" + "o - -")

    def test_case_2(self):
        self.check(
            "7 12\n"
            + "1 5\n"
            + "5 4\n"
            + "6 2\n"
            + "1 7\n"
            + "2 4\n"
            + "6 3\n"
            + "1 3\n"
            + "6 4\n"
            + "3 7\n"
            + "5 7\n"
            + "4 3\n"
            + "6 1",
            "- - o - o x o\n"
            + "- - - o - x -\n"
            + "x - - x - x o\n"
            + "- x o - x x -\n"
            + "x - - o - - o\n"
            + "o o o o - - -\n"
            + "x - x - x - -",
        )

    def test_case_3(self):
        self.check("1 0", "-")
