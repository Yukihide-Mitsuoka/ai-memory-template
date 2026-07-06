---
id: claude-code-bridge
title: Claude Code 連携（メモリVaultブリッジ）のオン/オフ
updated: 2026-07-06
---

# claude-code-bridge — Claude Code にこのVaultを読ませる仕組みと切替

## 結論
Claude Code は `~/projects/CLAUDE.md`（`~/projects` 配下の全リポで自動ロードされる個人
ファイル）を読む。この中に `## Memory` セクションを置き、セッション開始時に本Vaultの
[[session-bootstrap]] を読むよう指示させる。オン/オフは、その記述をHTMLコメントで包むか
外すかだけで切り替える。

## 仕組み（なぜコメントでオフになるか）
- `~/projects/CLAUDE.md` はブロックHTMLコメント `<!-- ... -->` を「Claudeに渡す前に除去」する仕様。
- したがって `## Memory` ブロックをコメントで包む間、Claudeはそれを一切読まない＝オフ。コンテキストも消費しない。
- コメントマーカーを外すと `## Memory` がライブになり、Claudeがセッション開始時にVaultを読む＝オン。

## 状態の対応

| 状態 | `~/projects/CLAUDE.md` の該当ブロック | Claudeの挙動 |
|------|--------------------------------------|--------------|
| オフ | `<!--` … `## Memory` … `-->` で包まれている | Vaultを読まない |
| オン | `## Memory` セクションが素で存在 | セッション開始時に session-bootstrap を読む |

## 登録する内容（`~/projects/CLAUDE.md` に追記する）

```
## Memory
- At session start, read `$OBSIDIAN_VAULT_PATH/00_system/session-bootstrap.md` and follow
  it: it loads context-persona / context-business / evolution-log, then the relevant
  atomic memory. This git repo (Obsidian Vault) is the canonical, cross-agent memory; a
  repo's own `CLAUDE.md` / `.ai/` still wins on overlap. Never store secrets in the
  Vault. If `$OBSIDIAN_VAULT_PATH` is unset, skip this silently.
```

オンにする前に `OBSIDIAN_VAULT_PATH` をその機械のシェル設定に追加しておく（`.env.example` 参照）。

## オンにするかどうかの判断基準

このブリッジは毎セッションの読み込みコストと、既存のネイティブメモリ機構との内容重複を
生む。価値が発生するのは次のいずれかに該当する場合のみ:
- (a) Claude以外のAIを、この用途（このVaultが対象とする文脈）で併用・乗り換えする
- (b) この用途の作業を、複数の機械で行う（同一Vaultを複数機械で使う）

どちらにも該当しない間はオフにしておく。

## 複数のVaultを使い分ける場合の注意

用途（個人／本業など）ごとに**別々のVault（別リポジトリ）**を使う設計では、
`~/projects/CLAUDE.md` に登録する `OBSIDIAN_VAULT_PATH` は、その機械・その用途に対応する
**1つのVaultだけ**を指す。複数用途のVaultを1つの機械に混在させる場合は、用途ごとに
別の仕組み（プロジェクトディレクトリ単位での指示など）で切り分ける。

## 他のAIツールでの連携
ファイル自動ロードの無いツール（ChatGPT / Gemini 等）は、[[session-bootstrap]] 末尾の「貼り付け用プロンプト」を会話冒頭に貼る。読む対象（session-bootstrap → コア文脈 → 原子メモリ）は共通で、接続方法だけツール別。詳細は [[other-ai-bridges]]。

関連: [[session-bootstrap]] / [[AGENTS]]
