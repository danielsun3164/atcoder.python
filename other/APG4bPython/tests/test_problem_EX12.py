from test_base import TestBase


class TestProblemEX12(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("5\n" + "300 450 200 400 350", "3")

    def test_case_2(self):
        self.check("1\n" + "400", "1")

    def test_case_3(self):
        self.check("10\n" + "883 940 579 641 979 999 331 842 667 518", "7")
