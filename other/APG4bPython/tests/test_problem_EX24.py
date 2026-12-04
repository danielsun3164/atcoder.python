from test_base import TestBase


class TestProblemEX10(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("3", "2")

    def test_case_2(self):
        self.check("67890", "45260")
