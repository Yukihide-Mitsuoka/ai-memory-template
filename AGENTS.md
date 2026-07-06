---
id: memory-protocol
title: AI メモリVault 運用規約（ベンダー中立）
updated: 2026-07-06
---

# AGENTS.md — AI メモリVault 運用規約

この Vault は、どの生成AI（Claude / GPT / Gemini 等）でも同じ手順で読み書きできる
「共有メモリ」である。特定ツールの機能に依存しない。全ファイルはプレーンMarkdownで、
Obsidian が無くても読める。

**新しいセッションを始めるAIは、まず [[session-bootstrap]] を読む。**

## 2層構造

| 層 | 場所 | 役割 | ロード方針 |
|----|------|------|-----------|
| コア文脈 | `10_context/`, `20_log/` | 恒久的な文脈（事業・ペルソナ・学習ログ） | セッション冒頭で常に読む |
| 原子メモリ | `30_memory/**` | 1事実=1ファイルの粒度で蓄積した事実 | 関連するものだけ想起して読む |
| 索引 | `MEMORY.md` | 原子メモリの一覧（1行/ファイル） | 常に読む→関連を辿る |
| 統括 | `00_system/000-ai-brain-moc.md` | 全体地図（MOC） | 迷ったら参照 |

## 原子メモリの書式（`30_memory/**`）

1ファイル=1事実。frontmatter を必須とする。

```
---
name: <kebab-case-slug>
description: <一行要約。想起時の関連判定に使う>
metadata:
  type: user | feedback | project | reference
updated: <YYYY-MM-DD>
---

<事実本体。feedback/project は **Why:** と **How to apply:** を続ける。
関連は [[other-name]] で張る。>
```

- `type` の意味: `user`=利用者が何者か / `feedback`=仕事の進め方への指示 / `project`=進行中の作業・決定 / `reference`=外部資料へのポインタ。
- 配置: `type` と同名のサブフォルダに置く（`30_memory/project/...` 等）。
- 保存後は `MEMORY.md` に1行追記する（`- [Title](path) — hook`）。
- 相対日付は絶対日付に変換する（"昨日" ではなく "2026-07-06"）。
- 保存前に重複を確認する。同じ事実が既にあれば新規作成せず既存を更新する。

## 自己進化ログ（`20_log/evolution-log.md`）

セッション中に得た「次からこうする」という学び・失敗の教訓を、末尾ではなく先頭に追記する
（新しいものが上）。書式は [[evolution-entry]] テンプレートに従う。恒久化すべき学びは
原子メモリ（`feedback`）へ昇格させ、ログにはその参照を残す。

## 保持ポリシー（鮮度管理）

- `project` メモリは変化が速い。完了・陳腐化したら削除するか、事実として残す価値があれば
  `updated` を更新して現状に書き直す。「古いまま放置」が最悪の状態。
- `user` / `feedback` は原則恒久。矛盾する新事実が出たら古い方を書き換える（併存させない）。
- 索引 `MEMORY.md` と実ファイルの不整合は defect。CI（`.github/workflows/validate.yml`）が
  wikilink 切れ・frontmatter 欠落・索引漏れを検出する。

## 定期棚卸し（consolidate）

月1回、または原子メモリが10件増えるごとに、いずれかのAIに次を実行させる:
1. `30_memory/**` を全走査し、重複・矛盾・陳腐化を検出して統合/修正/削除する。
2. `20_log/evolution-log.md` の「状態: 継続」項目を見直し、恒久化すべきものは
   `30_memory/feedback/` へ昇格、不要になったものは「破棄」に更新する。
3. `MEMORY.md` を実ファイルと一致させる。

## 禁止事項

- 秘密情報（APIキー・トークン・鍵・接続文字列）を書かない。参照は変数名のみ。
- 未確認の事実を断定しない。推測は推測と明示する。

## 変更の反映先（迷ったとき）

| 内容 | 置き場所 |
|------|---------|
| 利用者が何者か・好み | `10_context/context-persona.md` または `30_memory/user/` |
| 事業・ドメイン知識・用語 | `10_context/context-business.md` または `30_memory/reference/` |
| 進行中の作業・決定 | `30_memory/project/` |
| 仕事の進め方への指示 | `30_memory/feedback/` |
| セッションで得た教訓 | `20_log/evolution-log.md` |
