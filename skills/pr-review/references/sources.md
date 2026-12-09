# 出典（2026-12-08 取得）

| 資料 | 種類 | このスキルで使ったところ |
|---|---|---|
| Google Engineering Practices「コードレビューの観点」日本語訳 https://fujiharuka.github.io/google-eng-practices-ja/ja/review/reviewer/looking-for.html | 〔公式の訳〕 | 観点の順（設計→機能→複雑さ→テスト→命名→コメント→スタイル→ドキュメント）、作り込みすぎ、Nit、好みでブロックしない、ファイル全体の文脈、良い点を伝える |
| Google Style Guides https://google.github.io/styleguide/ | 〔公式〕 | プロジェクトにスタイルガイドが無いときの基準 |
| Addy Osmani ほか「How the Claude Code team does code review」2026-10-15 https://claude.dev/blog/solving-code-review-at-anthropic/ | 〔本人〕測定あり | リスクは変更内容で決める3段階、機械で済む確認を先に、指摘の検証（複数エージェントの合意）、Important/Nit/Pre-existing、スタイルだけの指摘を捨てる、件数から始めて無ければはっきり言う、ファイルと行を根拠に、同じ種類の問題をまとめる、3往復で打ち切り・差分だけ再レビュー・繰り返さない、人が残る判断 |
| npaka「AnthropicのAI時代のコードレビュー術」 https://note.com/npaka/n/ndb4b0f424ced | 〔まとめ〕 | 上記の日本語での確認 |
| STELAQ「AI生成コードのレビュー・テストはどう変えるべきか」 https://stelaq.co.jp/column/1791 | 〔まとめ〕 | AI生成コードに多い欠陥（範囲外の変更・存在しないAPI・異常系・既存規約との不整合・秘密情報・冗長さ・説明可能性）、AIだけで承認しない |
| AI開発ラボ「AIコードレビューのやり方」 https://ai-devlab.co.jp/2025/12/28/ai-code-review-guide/ | 〔まとめ〕宣伝あり | 入力の標準化（仕様・規約）、観点別に小さく、根拠のコード行を義務化、REVIEW.md への還元 |
| Yuma「AI駆動開発で生産性は上がったが、レビューがボトルネックになった話」 https://zenn.dev/yumaito0228/articles/25869bea56fadb | 〔本人〕 | 人が見る観点を絞る（テスト不足・破壊的なDB操作・件数増での性能劣化）、自動チェックを前段に |
