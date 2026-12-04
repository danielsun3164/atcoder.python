# TestBase 使い方ガイド

## 概要

`TestBase` は Python の標準ライブラリ `unittest` を拡張したテストベースクラスです。
`stdin` / `stdout` をすり替えてプログラムをテストします。
外部 zip ファイルからテストケースを自動的に読み込む機能も備えています。

---

## フォルダ構成

```
project/
├── pytest.ini
├── conftest.py
├── test_base.py
├── abc/
│   ├── abc001/
│   │   ├── problem_a.py       # テスト対象プログラム
│   │   └── test_problem_a.py  # テストプログラム
│   └── abc002/
│       ├── problem_a.py
│       └── test_problem_a.py
├── arc/
└── agc/
```

---

## セットアップ

### pytest.ini（プロジェクトルート）

```ini
[pytest]
addopts = -v
log_cli = true
log_cli_level = INFO
```

### conftest.py（プロジェクトルート）

```python
# 外部zipファイルが入っているフォルダのパス
# 不要な場合はコメントアウトしてください
DATA_FOLDER = r"C:\Users\xxx\zip_files"
```

---

## テスト対象プログラムの条件

- ファイル名は `problem_xxx.py`
- `main()` 関数を定義すること
- 標準入力（`stdin`）でデータを受け取り、標準出力（`stdout`）で結果を出力すること

```python
# problem_a.py の例
import sys

def main():
    for line in sys.stdin:
        line = line.strip()
        if line:
            print(int(line) * 2)

if __name__ == "__main__":
    main()
```

---

## テストプログラムの作成

### 基本ルール

- ファイル名は `test_problem_xxx.py`（`test_` + テスト対象ファイル名）
- `TestBase` を継承する
- テストメソッド名は `test_` で始める

```python
# test_problem_a.py
from test_base import TestBase

class TestProblemA(TestBase):

    def test_case_1(self): self.check("5", "10")
    def test_case_2(self): self.check("3\n7\n10", "6\n14\n20")
```

---

## check系メソッド一覧

### `check(input, expected)`

入力文字列と期待出力文字列を比較します。
末尾の `\n` は自動付与されるため不要です。

```python
def test_case_1(self): self.check("5", "10")
def test_case_2(self): self.check("3\n7\n10", "6\n14\n20")
```

---

### `check_result_is_empty(input)`

出力が空であることを検証します。

```python
def test_case_1(self): self.check_result_is_empty("invalid_input")
```

---

### `check_result_is_about(input, expected)`

出力が期待値の誤差範囲内であることを検証します。
クラス変数 `tolerance` の設定が必要です。

```python
class TestProblemA(TestBase):

    tolerance = 1e-6  # 誤差範囲を設定

    def test_case_1(self): self.check_result_is_about("input", 3.14)
```

---

### `check_result_lines(input, expected_lines)`

出力が複数行の場合に各行を個別に検証します。
`expected_lines` には `(検証関数, 期待値)` のタプルのリストを渡します。

```python
class TestProblemA(TestBase):

    tolerance = 1e-6

    def test_case_1(self):
        self.check_result_lines("input", [
            (self._assert_result_is_about, 3.14),  # 1行目：小数、誤差判定
            (self._assert_result_is,       "42" ),  # 2行目：整数、equals判定
        ])
```

---

## クラス変数一覧

| 変数名 | デフォルト値 | 説明 |
|---|---|---|
| `tolerance` | `None` | 誤差範囲。`check_result_is_about` を使う場合に設定する |
| `TEST_CASE` | `None` | 外部zipファイルのテストケース。例: `"abc001/D"` |
| `IN_DIR` | `"in"` | 入力フォルダ名 |
| `OUT_DIR` | `"out"` | 出力フォルダ名 |
| `FLOAT_DIGIT` | `50` | 浮動小数点数の仮数部の桁数定数 |

---

## 外部zipファイルを使ったテスト

### zipファイルの構成

```
abc001.zip
└── D/
    ├── in/
    │   ├── ケース1.txt
    │   └── ケース2.in
    └── out/
        ├── ケース1.txt
        └── ケース2.out
```

### 入力ファイルと出力ファイルの対応

| 入力ファイル | 出力ファイル |
|---|---|
| `ケース名.txt` | `ケース名.txt` |
| `ケース名.in` | `ケース名.out` |
| `ケース名`（拡張子なし） | `ケース名`（拡張子なし） |

### テストプログラムの例

`TEST_CASE` を設定するだけで、zip ファイル内のテストケースが自動的に読み込まれます。

```python
# test_problem_a.py
from test_base import TestBase

class TestProblemA(TestBase):

    TEST_CASE = "abc001/D"  # abc001.zip の D フォルダを使用
```

### 小数の誤差判定が必要な場合

```python
# test_problem_a.py
from test_base import TestBase

class TestProblemA(TestBase):

    TEST_CASE = "abc001/D"
    tolerance = 1e-6  # 誤差範囲を設定
```

---

## テストの実行方法

```bash
# 個別ファイルの実行
pytest abc/abc001/test_problem_a.py

# フォルダ単位の実行
pytest abc/abc001/

# プロジェクト全体の実行
pytest
```

---

## ログの確認

`log_info` メソッドを使ってログを出力できます。

```python
def test_case_1(self):
    self.log_info("テストケース1を実行します。")
    self.check("5", "10")
```
