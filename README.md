# rebul

コードを書くときと、差分をレビューするときのためのエージェントスキル集です。

[セットアップ手順（setup.yaml）](setup.yaml)

## Pi なしで始める（新しいツールのインストール不要）

普段使っているエージェントやチャットで使えます。公開されている `rebul` の閲覧・クローンに特別な権限は不要です。別の作業対象が非公開の場合は、そのリポジトリの閲覧権限が必要です。作業対象を他の人に共有したり、アクセス権を変えたりする必要はありません。チャットに渡すのは、そのサービスで扱ってよい内容だけにしてください。秘密情報は含めないでください。

| やりたいこと | 読ませるファイル |
| --- | --- |
| 実装・修正：小さく変更し、検証結果・リスク・戻し方を示す | [`skills/kakikomu/SKILL.md`](skills/kakikomu/SKILL.md) |
| 差分のレビュー：重要度とファイル・行番号付きで指摘する | [`skills/yomitoku/SKILL.md`](skills/yomitoku/SKILL.md) |

**ファイルを読めるツール:** スキルのパスと依頼をそのまま渡します。下の例は `rebul` のルートからのパスです。別のリポジトリを開いている場合は、手元の `rebul` にある `SKILL.md` の絶対パスに置き換えてください。

```text
skills/kakikomu/SKILL.md を読んで、その手順に沿って 1〜15 を表示する FizzBuzz を fizzbuzz.py に実装・検証して。push や PR 作成はしないで。
```

```text
skills/yomitoku/SKILL.md を読んで、その手順に沿って fizzbuzz.py の未コミット差分を、出力が変わらないかに注目してレビューして。ファイルの修正や外部投稿はせず、結果はこの会話に返して。
```

**手元のファイルを読めないチャット:** 対象の `SKILL.md` を添付するか、全文を貼ります。上の例の先頭を「添付（または以下）の `SKILL.md` を読んで」に変えてください。実装なら仕様と関連コード、レビューなら変更の意図・基準点（変更前の版）・差分・行番号の根拠になる変更後のファイルを渡します。添付できなければ本文に貼り、ローカルを編集できない場合は差分案を返すよう頼みます。

**レビューの引用照合:** Python 3 を実行でき、レビュー対象と同じ版のファイル・指摘ファイル・[`check_findings.py`](skills/yomitoku/scripts/check_findings.py) がそろう場合は、[照合手順](#指摘の引用を照合する)を使います。ファイルを添付できても Python を実行できるとは限りません。実行できない場合は結果に「引用照合は未実行」と書いてもらい、必要なら手元で照合してください。テストなども実行できなければ未実行とし、レビューは人の承認の代わりにしません。

## CLI でスキル名・短縮コマンドを使う（任意）

### Claude Code: `/kk` と `/yt`

Claude Code を利用済みなら、`rebul` のルートで `claude` を起動するだけです。初回に信頼確認が出たら、内容を確認し、信頼できる場合にだけ進んでください。既に開いていてコマンドが出ない場合は起動し直します。別の作業リポジトリで使うなら、そのルートで `claude --add-dir "/path/to/rebul"` を実行してください（`/path/to/rebul` は手元のパスに置換）。

```text
/kk FizzBuzz を fizzbuzz.py に実装・検証して。push や PR 作成はしないで。
/yt fizzbuzz.py の未コミット差分を、出力が変わらないかに注目してレビューして。対象ファイルの修正や外部投稿はせず、結果はこの会話に返して。
```

それぞれ別の依頼として入力します。Pi と同様、引数なしでは実装・レビュー・外部投稿を始めず、依頼内容だけを尋ねます。[Claude Code 公式のプロジェクトスキル](https://code.claude.com/docs/en/skills)を使っており、スキルのコピーやグローバル設定は不要です。

### Codex CLI: `$kakikomu` と `$yomitoku`

Codex CLI では、このリポジトリの `/kk`・`/yt` は登録されません。最短は上のパス指定で、初回設定も不要です。名前で呼び出したい場合のみ、作業リポジトリのルートに `.agents/skills/` を作り、`rebul` の `skills/kakikomu/` と `skills/yomitoku/` をフォルダごとその中にコピーします（同名のフォルダがあれば上書きしないでください）。そのルートで `codex` を開き、`/skills` または `$` の補完でスキルを選びます。コピー後に表示されなければ Codex を起動し直します。

```text
$kakikomu FizzBuzz を fizzbuzz.py に実装・検証して。push や PR 作成はしないで。
$yomitoku fizzbuzz.py の未コミット差分を、出力が変わらないかに注目してレビューして。対象ファイルの修正や外部投稿はせず、結果はこの会話に返して。
```

それぞれ別の依頼として入力します。配置場所と呼び出し方は [Codex 公式の Agent Skills](https://developers.openai.com/codex/skills)を参照してください。コピー先のプロジェクトにスキルをコミット・共有する手順ではありません。

### その他のエージェントでスキルを登録する場合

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

## `yomitoku` のレビュー例：FizzBuzz の判定順

### レビュー入力

上の実装を `fizzbuzz.py` に保存した版を基準に、出力を変えずに条件を整理するつもりで、15 の倍数判定を 3 の倍数判定の後ろに移したとします。これは一時ファイルで再現した架空の差分です。上の実装例には適用していません。

```diff
-    if number % 15 == 0:
-        return "FizzBuzz"
     if number % 3 == 0:
         return "Fizz"
+    if number % 15 == 0:
+        return "FizzBuzz"
```

Pi での依頼例（上の変更が未コミットの場合）：

```text
/yt fizzbuzz.py の未コミット差分を、判定順を変えても出力が変わらないか確認してレビューして
```

### レビュー出力

[yomitoku の書式](skills/yomitoku/SKILL.md#返す形)で、再現結果に基づいて書いたレビューです。行番号は変更後の `fizzbuzz.py` を指します。

```text
Important 1件・Nit 0件・Pre-existing 0件
リスク: 中（出力に関わる条件分岐の変更）。

実行した確認:
- 変更前後で python3 fizzbuzz.py を実行（どちらも終了コード 0）。15 行目は変更前が FizzBuzz、変更後が Fizz。
- python3 skills/yomitoku/scripts/check_findings.py "$tmp/findings.md" --root "$tmp/review-target"（終了コード 0、1/1 OK）。
- lint・型チェック・ビルドは未実施。

[Important] fizzbuzz.py:15 `if number % 15 == 0:`
15 は先に 3 の倍数判定に当たり、Fizz が返るため、FizzBuzz になりません。
15 の倍数判定を 3 と 5 の倍数判定より前に戻してください。

人が判断すべき点: 修正と再確認を受けてマージするかどうか。
```

`$tmp` はサンプルの指摘ファイルと変更後の `fizzbuzz.py` を置いた一時ディレクトリです。引用の照合方法は次の節を参照してください。

## 指摘の引用を照合する

Python 3 の標準ライブラリのみを使用します。レビュー対象の差分と同じ版のファイルを手元に用意し、UTF-8 の指摘ファイルに `` [Important] src/example.py:3 `return total` `` のような見出しを1件1行で書きます。パスは対象リポジトリのルートからの相対パス（空白なし）です。以下は `rebul` のルートから実行します。`findings.md` と `../review-target` は実際の指摘ファイルと対象リポジトリのパスに置き換えてください。

```sh
python3 skills/yomitoku/scripts/check_findings.py --help
python3 skills/yomitoku/scripts/check_findings.py findings.md --root ../review-target
```

ファイルと行番号が実在し、指定行の前後2行以内に引用が見つかれば合格です。終了コードは `0`（全件合格）、`1`（不一致あり）、`2`（認識できる指摘なし、または引数エラー）です。指摘が0件であることを確認済みなら `--allow-empty` を付けられます。チェッカーは引用を照合するもので、指摘内容の正しさは判定しません。
