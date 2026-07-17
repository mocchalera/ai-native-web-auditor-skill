# AI Native Web Auditor / Implementer Skill

SEO、AIO、LLMO、AIクローラー方針、構造化データ、証拠・ファクト管理、Core Web Vitals、アクセシビリティ、AIエージェント対応をまとめて監査・実装・検証するためのスキルです。採用サイト向けには、求人情報、`JobPosting`、社員取材、応募導線を扱う `recruiting` プロファイルを備えています。

## 対応エージェント

| エージェント | 同梱ファイル |
|---|---|
| OpenAI Codex | `AGENTS.md`、`.agents/skills/ai-native-web-auditor/SKILL.md` |
| Claude Code | `CLAUDE.md`、`.claude/skills/ai-native-web-auditor/SKILL.md`、`.claude/rules/` |
| Google Antigravity | `.agent/skills/ai-native-web-auditor/SKILL.md` |
| Cursor | `.cursor/rules/ai-native-web-auditor.mdc` |
| AGENTS.md対応エージェント | ルートの`AGENTS.md` |

## このスキルの思想

> 人間には体験を。AIには真実を。エージェントには行動を。

これからのWebサイトは、単なる情報掲載ページではなく、以下の3層を持つブランドインターフェースになります。

1. **Human Experience Layer**: 人間が理解し、信頼し、好きになり、行動するための体験層。
2. **AI Truth Layer**: AI検索・LLMが誤読せず、引用・比較・要約できる公式情報層。
3. **Agent Action Layer**: AIエージェントが問い合わせ、予約、購入、比較などを安全に実行できる行動層。

## 注意

このスキルは、検索順位、インデックス、AI Overview掲載、ChatGPT引用、流入、CVを保証しません。

目指すのは、以下のような「実装上の最善状態」です。

- 重大なクロール・インデックス欠陥がない
- 人間向け本文と構造化データが矛盾しない
- AI検索やLLMが公式情報を正しく読める
- 構造化データが妥当で、虚偽や誇張がない
- フォームや購入・予約導線が人間にもエージェントにも扱いやすい
- 継続監視の指標が定義されている

## 使い方

```text
AI Native Web Auditorスキルを使って、https://example.com をSEO、AIO、LLMO、構造化データ、AIクローラー方針、Agent-ready UXの観点で監査し、優先順位付きの修正案を出してください。
```

静的HTMLの簡易監査は以下で実行できます。

```bash
python3 .agents/skills/ai-native-web-auditor/scripts/audit_site.py https://example.com --max-pages 20 --format markdown --out audit-report.md
```

採用サイトでは `recruiting` プロファイルを指定します。

```bash
python3 .agents/skills/ai-native-web-auditor/scripts/audit_site.py https://example.com/careers --profile recruiting --max-pages 20 --format markdown
```
