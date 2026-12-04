from test_base import TestBase


class TestProblemEX16(TestBase):

    # =========================================================
    # テストケース
    # =========================================================
    def test_case_1(self):
        self.check(
            "8 6\n" + "apple is solution dog hospital tree success cat",
            "solution hospital success",
        )

    def test_case_2(self):
        self.check(
            "10 5\n" + "study pen computer car table bus education phone veil aide",
            "study computer table education phone",
        )

    def test_case_3(self):
        self.check("5 10\n" + "selection island advice training trial", "")
