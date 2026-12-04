from test_base import TestBase


class TestProblemEX15(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("3 400\n" + "100 100 130\n" + "270 300 250", "3")

    def test_case_2(self):
        self.check(
            "10 600\n"
            + "70 110 90 120 90 20 260 150 220 150\n"
            + "170 100 250 350 60 280 450 460 20 220",
            "2",
        )

    def test_case_3(self):
        self.check("3 200\n" + "100 100 100\n" + "100 100 100", "9")

    def test_case_4(self):
        self.check("1 0\n" + "100\n" + "200", "0")
