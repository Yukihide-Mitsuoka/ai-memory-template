---
id: other-ai-bridges
title: Claude 以外のAIツールとの連携手順
updated: 2026-07-06
---

# other-ai-bridges — Claude 以外のAIをこのVaultに接続する

## 前提: 実際の使い方

Vault自体を作業ディレクトリとして開くことは想定しない。実際はプロジェクトディレクトリを
開いて作業し、そこから外部のVaultを参照させる。プロジェクトディレクトリが独自の開発規約
（例: `CLAUDE.md`・`.ai/`・`AGENTS.md`）を持つこともあれば、持たないこともある。

このとき参照先は**2つの独立したもの**であり、別々に指示が要る。

| 参照先 | 存在する条件 | 内容 |
|--------|-------------|------|
| ①プロジェクト規約（`<product-dir>/CLAUDE.md`・`.ai/`・`<product-dir>/AGENTS.md`） | プロジェクトが独自に持つ場合のみ存在 | 開発規約・ガードレール・スキル |
| ②メモリVault（本Vault。`$OBSIDIAN_VAULT_PATH`） | プロジェクトディレクトリの外に存在 | ペルソナ・事業知識・教訓・原子メモリ |

②は①の中に無い（別ディレクトリ）ため、①用の自動読込機構があっても②は自動では読まれない。
毎回、または一度だけツールの全体設定に、②専用の指示を入れる必要がある。

## 名前の一致に注意（別物になりうる）

プロジェクト側の `AGENTS.md`（開発ルールの入口）と、本Vault直下の `AGENTS.md`
（メモリの書式契約）は、同名でも別ファイル・別内容になりうる。ツールが「cwd の
`AGENTS.md` を自動で読む」機能を持っていても、それは①だけ。②は別ディレクトリにあるため
対象外。

## ②メモリVaultへの接続方法（ツール能力別）

| ツールの能力 | 方式 |
|--------------|------|
| ローカルファイルを読める（Cursor, Codex CLI, Gemini CLI 等） | 下記の一言をセッション開始時、またはツールのユーザー全体設定に一度だけ登録 |
| ファイル添付ができる（ChatGPT, Gemini web 等） | コア文脈3ファイルを添付＋起動プロンプト |
| テキストしか渡せない | 起動プロンプト＋必要ノートの本文貼り付け |

### ローカルファイルを読めるツール

毎回、または一度だけツールの全体設定に登録する一言:

> `$OBSIDIAN_VAULT_PATH/00_system/session-bootstrap.md` を読んで従え。

- Claude Code: `~/projects/CLAUDE.md` の `## Memory` セクションがこれに相当（[[claude-code-bridge]]）。
- Cursor: 「Rules for AI」等、プロジェクトを跨ぐユーザー全体設定があればそこに登録すれば毎回言わずに済む。無ければセッションごとに指示する。
- `<product-dir>/AGENTS.md` を自動で読むツール: それは①の話であり②とは無関係。②は上記の一言を別途必要とする。

### ChatGPT（ファイル読取なしの場合）

1. Custom Instructions（またはプロジェクトの Instructions）に登録:

   > あなたは私の共有メモリVaultの規約に従う。会話に添付された
   > context-persona / context-business / evolution-log を私の文脈として扱い、
   > 同期してから回答せよ。新しい恒久事実や教訓は、Vaultの書式
   > （frontmatter: name/description/metadata.type/updated）で「メモリ追記案」として
   > コードブロックで提示せよ。私がVaultに保存する。

2. 会話開始時に `10_context/context-persona.md`・`10_context/context-business.md`・
   `20_log/evolution-log.md` を添付する（またはプロジェクトのファイルとして常設）。
3. 会話終了時に「メモリ追記案があれば出力して」と指示し、出力をVaultに保存して
   `MEMORY.md` を更新、commit/push する。

### Gemini（web）

方式はChatGPTと同じ。Saved Info または Gem の Instructions に上記の登録文を入れ、
コア文脈3ファイルを添付する。

## メモリの読み書き（プロジェクト作業中でも変わらない）

- **読む**: session-bootstrap → コア文脈3点 → `MEMORY.md` → 関連する原子メモリ。
  プロジェクトの中身とは無関係に、同じ順序。
- **書く**: 新しい恒久事実（横断的なペルソナ・事業知識・教訓）はプロジェクト側ではなく
  **本Vault側**の `30_memory/**` に追加する。プロジェクト固有の決定はプロジェクト側の
  正典に書き、Vaultに重複させない。
- ファイルを書けないツールは「メモリ追記案」をテキストで出させ、人間がVaultへ保存する。
  書けるツールは [[AGENTS]] の書式で直接書き、`MEMORY.md` を更新して commit/push する。
- いずれも秘密情報は書かない。

関連: [[session-bootstrap]] / [[claude-code-bridge]] / [[AGENTS]]
