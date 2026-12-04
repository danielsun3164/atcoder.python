from test_base import TestBase


class TestProblemEX10(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check("3", "7")

    def test_case_2(self):
        self.check("987654321098765", "5977712553952371")
