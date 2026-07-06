---
id: obsidian-plugins
title: Obsidian プラグイン方針と導入手順
updated: 2026-07-06
---

# obsidian-plugins — プラグイン方針と導入手順

## 方針

- Vault の正典はプレーンMarkdown。プラグインは**閲覧・入力の補助**に限定し、
  プラグインがないと読めない・壊れる状態を作らない（ベンダー中立の維持）。
- `MEMORY.md` 索引は手書きが正典。Dataview を入れる場合も「索引の検算・閲覧」用途とし、
  Dataviewクエリだけが情報源のページを作らない（他AIはクエリを実行できないため）。
- 導入は必要になってから最小限にする。

## 推奨プラグインと用途

| プラグイン | 用途 | 必要になる条件 |
|-----------|------|----------------|
| Dataview | frontmatter から原子メモリ一覧を動的表示し、`MEMORY.md` の漏れを目視検算 | メモリが増えて索引漏れが起き始めたら |
| Templater | `90_templates/` の雛形を日付自動挿入つきで展開 | 手動コピーが煩雑になったら |

CI（`.github/workflows/validate.yml`）が索引漏れを機械検出するため、Dataview は必須ではない。

## 導入手順（共通）

1. Obsidian → Settings → Community plugins → 「Turn on community plugins」
   （Restricted mode を解除）。
2. Browse で名前検索 → Install → Enable。
3. `.obsidian/community-plugins.json` と `.obsidian/plugins/<name>/` が生成される。
   設定を端末間で共有したい場合はこれらを commit する。

## Dataview 検算クエリ例（導入した場合）

````
```dataview
TABLE description, updated FROM "30_memory" SORT file.folder, updated DESC
```
````

この一覧と `MEMORY.md` の行数が一致していれば索引に漏れがない。

関連: [[AGENTS]] / [[MEMORY]]
