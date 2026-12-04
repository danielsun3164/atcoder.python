import sys
import io
import re
import unittest
import zipfile
import importlib
import logging
from pathlib import Path


class TestBase(unittest.TestCase):

    FLOAT_DIGIT = 50  # 浮動小数点数の仮数部の桁数定数
    tolerance = None  # 誤差範囲。小数判定が必要なテストクラスで代入する
    TEST_CASE = None  # 例: "abc001/D"
    IN_DIR = "in"     # 入力フォルダ名
    OUT_DIR = "out"   # 出力フォルダ名

    @classmethod
    def setUpClass(cls):
        # tests/ の親フォルダを sys.path に追加
        parent_path = Path(sys.modules[cls.__module__].__file__).parent.parent
        if str(parent_path) not in sys.path:
            sys.path.insert(0, str(parent_path))

        """サブクラスのファイル名からテスト対象モジュールを動的にインポートする"""
        module_name = Path(cls.__module__).stem.removeprefix("test_")
        module = importlib.import_module(module_name)
        cls.main = staticmethod(module.main)

        # DATA_FOLDER の取得
        try:
            import conftest
            cls.data_folder = getattr(conftest, "DATA_FOLDER", None)
        except ImportError:
            cls.data_folder = None

        # check_external の自動実行
        cls.check_external()

    def run_program(self, input: str) -> str:
        """stdin/stdout をすり替えてプログラムを実行し、出力結果を返す"""
        fake_stdin = io.StringIO(input)
        fake_stdout = io.StringIO()

        original_stdin = sys.stdin
        original_stdout = sys.stdout

        try:
            sys.stdin = fake_stdin
            sys.stdout = fake_stdout
            self.main()
        finally:
            sys.stdin = original_stdin
            sys.stdout = original_stdout

        return fake_stdout.getvalue()

    # =========================================================
    # assert系メソッド（Protected）
    # =========================================================

    def _assert_tolerance_exists(self):
        """toleranceが設定されていることを検証する"""
        if self.tolerance is None:
            raise ValueError("toleranceが設定されていません。toleranceの値を設定してください。")

    def _assert_result_is(self, expected: str, actual: str):
        """期待出力文字列と実際の出力を比較する"""
        self.assertEqual(expected, actual)

    def _assert_result_is_empty(self, actual: str):
        """実際の出力が空であることを検証する"""
        self.assertEqual("", actual)

    def _assert_number_is_about(self, expected: float, actual: float, tolerance: float):
        """実際の数値が期待値の誤差範囲内であることを検証する"""
        max_val = (2 ** self.FLOAT_DIGIT) * tolerance
        while expected > max_val:
            max_val *= 2.0
            tolerance *= 2.0
        self.assertTrue(
            abs(actual - expected) < tolerance,
            msg=f"actual={actual}, expected={expected}, tolerance={tolerance}, diff={abs(actual - expected)}"
        )

    def _assert_result_is_about(self, expected: float, actual: str):
        """実際の出力文字列をfloatに変換し、誤差範囲内であることを検証する"""
        self._assert_number_is_about(expected, float(actual), self.tolerance)

    # =========================================================
    # check系メソッド（Public）
    # =========================================================

    def check(self, input: str, expected: str):
        """入力文字列と期待出力文字列を受け取り、結果を検証する"""
        actual = self.run_program(input + "\n")
        self._assert_result_is(expected + "\n", actual)

    def check_result_is_empty(self, input: str):
        """出力が空であることを検証する"""
        actual = self.run_program(input + "\n")
        self._assert_result_is("", actual)

    def check_result_is_about(self, input: str, expected: float):
        """出力が期待値の誤差範囲内であることを検証する"""
        self._assert_tolerance_exists()
        actual = self.run_program(input + "\n").strip()
        self._assert_result_is_about(expected, actual)

    def check_result_lines(self, input: str, expected_lines: list):
        """
        出力が複数行の場合に各行を個別に検証する。
        expected_lines には (検証関数, 期待値) のタプルのリストを渡す。
        """
        actual = self.run_program(input + "\n")
        actual_lines = actual.strip().split("\n")

        self.assertEqual(
            len(expected_lines), len(actual_lines),
            msg=f"行数が異なります。expected={len(expected_lines)}, actual={len(actual_lines)}"
        )

        for i, (assert_func, expected) in enumerate(expected_lines):
            assert_func(expected, actual_lines[i])

    def _check_external_case(self, input: str, expected: str):
        """
        外部zipファイルから読み取ったinput/outputを検証するメソッド。
        toleranceが設定されている場合は誤差判定、そうでない場合は文字列一致で検証する。
        """
        actual = self.run_program(input)
        if self.tolerance is not None:
            self._assert_result_is_about(float(expected.strip()), actual)
        else:
            self._assert_result_is(expected, actual)

    @classmethod
    def check_external(cls):
        """
        DATA_FOLDER と TEST_CASE の定義を確認し、
        外部zipファイルと対象フォルダの存在を確認する。
        in/out ファイルを読み取り、動的にテストメソッドを生成する。
        """
        if cls.data_folder is None or cls.TEST_CASE is None or "/" not in cls.TEST_CASE:
            return

        file, directory = cls.TEST_CASE.split("/", 1)
        zip_path = Path(cls.data_folder) / f"{file}.zip"
        if not zip_path.exists():
            return

        with zipfile.ZipFile(zip_path, "r") as zf:
            zf_path  = zipfile.Path(zf)
            dir_path = zf_path / directory
            if not dir_path.is_dir():
                return

            in_path  = dir_path / cls.IN_DIR
            out_path = dir_path / cls.OUT_DIR
            if not in_path.is_dir() or not out_path.is_dir():
                return

            for in_file in in_path.iterdir():
                if in_file.is_dir():
                    continue

                case_name    = Path(in_file.name).stem
                out_filename = re.sub(r"\.in$", ".out", in_file.name)
                out_file     = out_path / out_filename
                if not out_file.exists():
                    continue

                input    = in_file.read_text(encoding="utf-8")
                expected = out_file.read_text(encoding="utf-8")

                def make_test(inp, out):
                    def test(self):
                        self._check_external_case(inp, out)
                    return test

                test_method          = make_test(input, expected)
                test_method.__name__ = case_name
                setattr(cls, case_name, test_method)

    def log_info(self, message: str):
        """INFOレベルのログを出力する"""
        logging.info(message)
