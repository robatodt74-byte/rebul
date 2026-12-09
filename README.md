# rebul

コードを書くときと、差分をレビューするときのためのエージェントスキル集です。

| スキル | 使う場面 |
| --- | --- |
| [`kakikomu`](skills/kakikomu/SKILL.md) | 機能追加や不具合修正。変更を小さく保ち、実装者が検証を済ませ、目的・テスト・リスク・戻し方を説明します。 |
| [`yomitoku`](skills/yomitoku/SKILL.md) | PR・ブランチ・未コミットの差分を評価するとき。重要度とファイル・行番号の根拠を添えて指摘を返します。レビューは承認の代わりにはなりません。 |

## 導入

このリポジトリをクローンし、利用するエージェントのスキル検索先に `skills/` を指定するか、そのエージェントが指定する配置先に使いたいスキルのフォルダを丸ごとコピーしてください。`SKILL.md` と `references/`・`scripts/` の相対配置を保ちます。`kakikomu` から共通の出典をたどるには、両スキルを同じ親フォルダに置いてください。依頼時には、実装なら `kakikomu`、差分の評価なら `yomitoku` を指定します。

### Pi の短縮コマンド

| コマンド | 読み込むスキル | 入力例 |
| --- | --- | --- |
| `/kk` | [`kakikomu`](skills/kakikomu/SKILL.md) | `/kk FizzBuzz を実装して` |
| `/yt` | [`yomitoku`](skills/yomitoku/SKILL.md) | `/yt main...HEAD をエラー処理に注目してレビューして` |

`rebul` のルートで `pi` を起動し、プロジェクトを信頼すると、`.pi/prompts/` の[プロジェクト用テンプレート](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/prompt-templates.md)が登録されます。すでに同じルートで開いているセッションでは、反映に `/reload` を実行してください。テンプレートを無効にしている場合や、別のディレクトリで起動した場合は自動登録されません。

利用には Pi の `read` ツールが必要です。短縮コマンドは、このリポジトリの `SKILL.md` を読むよう Pi に指示し、コマンドに続く引数をすべて依頼として渡します。引数なしの場合は、実装・レビュー・外部投稿を始めずに依頼内容を尋ねる指示になります。短縮コマンドを使うだけなら、別途スキルをインストールする必要はありません。既存のスキル名や導入方法は変わりません。

## `kakikomu` の実装例：Python の FizzBuzz

[`kakikomu`](skills/kakikomu/SKILL.md) の手順に沿って、1〜15を表示する FizzBuzz を実装・検証しました。`fizzbuzz` の docstring には、関数の役割と判定順の理由を書いています。入力はコード内で生成するため、外部入力の検証は行いません。

次のコードを `fizzbuzz.py` に保存し、`python3 fizzbuzz.py` を実行してください。

```python
"""
    1から15までの FizzBuzz を1行ずつ表示する。
    直接実行すると、各整数を fizzbuzz に渡して表示する。
"""


def fizzbuzz(number: int) -> str:
    """
        整数を FizzBuzz のルールに従って表示用の文字列に変換する。

        3と5の両方で割り切れる数を先に判定し、Fizz や Buzz だけを返すのを防ぐ。
    """
    if number % 15 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"
    return str(number)


if __name__ == "__main__":
    for number in range(1, 16):
        print(fizzbuzz(number))
```

実行結果：

```text
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

**検証:** READMEからコードを取り出して `python3 fizzbuzz.py` で再実行し、標準出力を期待値と `diff -u` で照合しました。1（通常値）、3（Fizz）、5（Buzz）、15（FizzBuzz）を含む全15行が一致しました。実装の `number % 15 == 0` を一時的に `number % 15 == 1` に変えると照合が失敗し、元に戻すと合格しました。

## 指摘の引用を照合する

Python 3 の標準ライブラリのみを使用します。レビュー対象の差分と同じ版のファイルを手元に用意し、UTF-8 の指摘ファイルに `` [Important] src/example.py:3 `return total` `` のような見出しを1件1行で書きます。パスは対象リポジトリのルートからの相対パス（空白なし）です。以下は `rebul` のルートから実行します。`findings.md` と `../review-target` は実際の指摘ファイルと対象リポジトリのパスに置き換えてください。

```sh
python3 skills/yomitoku/scripts/check_findings.py --help
python3 skills/yomitoku/scripts/check_findings.py findings.md --root ../review-target
```

ファイルと行番号が実在し、指定行の前後2行以内に引用が見つかれば合格です。終了コードは `0`（全件合格）、`1`（不一致あり）、`2`（認識できる指摘なし、または引数エラー）です。指摘が0件であることを確認済みなら `--allow-empty` を付けられます。チェッカーは引用を照合するもので、指摘内容の正しさは判定しません。
