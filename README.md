# yomikaku

コードを書くときと、差分をレビューするときのためのエージェントスキル集です。

| スキル | 使う場面 |
| --- | --- |
| [`code-writing`](skills/code-writing/SKILL.md) | 機能追加や不具合修正。変更を小さく保ち、実装者が検証を済ませ、目的・テスト・リスク・戻し方を説明します。 |
| [`pr-review`](skills/pr-review/SKILL.md) | PR・ブランチ・未コミットの差分を評価するとき。重要度とファイル・行番号の根拠を添えて指摘を返します。レビューは承認の代わりにはなりません。 |

## 導入

このリポジトリをクローンし、利用するエージェントのスキル検索先に `skills/` を指定するか、そのエージェントが指定する配置先に使いたいスキルのフォルダを丸ごとコピーしてください。`SKILL.md` と `references/`・`scripts/` の相対配置を保ちます。`code-writing` から共通の出典をたどるには、両スキルを同じ親フォルダに置いてください。依頼時には、実装なら `code-writing`、差分の評価なら `pr-review` を指定します。

## 指摘の引用を照合する

Python 3 の標準ライブラリのみを使用します。レビュー対象の差分と同じ版のファイルを手元に用意し、UTF-8 の指摘ファイルに `` [Important] src/example.py:3 `return total` `` のような見出しを1件1行で書きます。パスは対象リポジトリのルートからの相対パス（空白なし）です。以下は `yomikaku` のルートから実行します。`findings.md` と `../review-target` は実際の指摘ファイルと対象リポジトリのパスに置き換えてください。

```sh
python3 skills/pr-review/scripts/check_findings.py --help
python3 skills/pr-review/scripts/check_findings.py findings.md --root ../review-target
```

ファイルと行番号が実在し、指定行の前後2行以内に引用が見つかれば合格です。終了コードは `0`（全件合格）、`1`（不一致あり）、`2`（認識できる指摘なし、または引数エラー）です。指摘が0件であることを確認済みなら `--allow-empty` を付けられます。チェッカーは引用を照合するもので、指摘内容の正しさは判定しません。
