---
id: vault-readme
title: ai-memory-template
updated: 2026-07-06
---

# ai-memory-template — ベンダー中立・可搬なAIメモリVaultのテンプレート

どの生成AIでも同じ手順で読み書きできる記憶Vaultの**空の雛形**。プレーンMarkdown＋Git版管理。
Obsidian はリンク / グラフの閲覧に使うが、Obsidian が無くても全ファイルは読める。

内容（個人の文脈・記憶）は含まない。含むのは**仕組み**（構造・規約・整合性CI・複数AI連携
手順）だけ。用途ごとに「Use this template」で独立したリポジトリを作り、そこに内容を書く。

## 使い方

1. GitHubの「Use this template」で新しいリポジトリを作る（用途ごとに1つ。例: 個人用・
   本業用は別リポジトリにする。1つのVaultを複数の文脈で共有しない）。
2. `{{VAULT_NAME}}` 等のプレースホルダを実際の名前に置換する。
3. `.env.example` を参照し、使う機械の `OBSIDIAN_VAULT_PATH` を決めてシェル設定に追加する。
4. Obsidianで「Open folder as vault」して開く。
5. `10_context/context-persona.md`・`10_context/context-business.md` のTODOを埋める。
6. AI向けの接続は [00_system/claude-code-bridge.md](00_system/claude-code-bridge.md)（Claude Code）・
   [00_system/other-ai-bridges.md](00_system/other-ai-bridges.md)（それ以外）を参照。

## 使い方（AI向け）
新しいAIセッションは [00_system/session-bootstrap.md](00_system/session-bootstrap.md) を最初に読む。
運用規約は [AGENTS.md](AGENTS.md)。

## 保守
- 保持ポリシー・定期棚卸しの手順は [AGENTS.md](AGENTS.md) 参照。
- 整合性チェック（frontmatter・wikilink・索引漏れ）は `scripts/validate_vault.py`（CI: `.github/workflows/validate.yml`）が自動実行する。手元では `python scripts/validate_vault.py`。
- Obsidianプラグイン方針は [00_system/obsidian-plugins.md](00_system/obsidian-plugins.md)。

## 構造
| ディレクトリ | 役割 |
|-------------|------|
| `00_system/` | 統括MOC・セッション同期メタプロンプト・連携手順 |
| `10_context/` | 恒久文脈（事業・ペルソナ）。テンプレートはTODOのみ |
| `20_log/` | 自己進化ログ。テンプレートは空 |
| `30_memory/` | 原子メモリ（1事実1ファイル。user / feedback / project / reference）。テンプレートは空 |
| `90_templates/` | 原子メモリ・進化ログの雛形 |

## 複数のVaultを持つ場合の境界

用途（個人／本業など）が異なる複数のVaultが必要な場合、**同一リポジトリを複数機械に
cloneして共有しない**。用途ごとに、この`ai-memory-template`から独立に
「Use this template」して別リポジトリを作る。共有するのは仕組みだけで、内容は用途間で
一切共有しない。

## PC別パス（可搬性）
Vaultの実体パスは機械ごとに異なる。ハードコードせず環境変数 `OBSIDIAN_VAULT_PATH` で参照する。

Windows上でObsidianを使う場合、Vault実体はNTFS上に置く。`\\wsl.localhost\...`（WSLの9P
ネットワークファイルシステム）上ではObsidianのファイル監視が `EISDIR ... watch` エラーで
失敗するため不可。WSLから使う場合は、Windows実体への同名シンボリックリンクを作り、パスを
統一する（`.env.example` 参照）。

## 同期（Git）
- 初回（他PC・同一用途の場合のみ）: `git clone <this-repo-url>`
- 日常: 作業前 `git pull` / 変更後 `git add -A && git commit -m "..." && git push`
