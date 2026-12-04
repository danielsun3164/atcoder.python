from test_base import TestBase


class TestProblemEX13(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("2\n" + "5 7\n" + "4 10\n" + "9 2", "1848")

    def test_case_2(self):
        self.check(
            "3\n" + "100 100 100\n" + "100 100 100\n" + "100 100 100", "27000000"
        )

    def test_case_3(self):
        self.check("5\n" + "95 20 74 81 10\n" + "100 50 32 84 31\n" + "0 0 0 0 0", "0")

    def test_case_4(self):
        self.check("2\n" + "10 0\n" + "0 5\n" + "1 1", "100")
