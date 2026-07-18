# Wanghan-CPLEX-BOOK

Knowledge-base skill for **Decision Optimization with IBM ILOG CPLEX Optimization Studio: A Hands-On Introduction to Modeling with the Optimization Programming Language (OPL)** (Stefan Nickel, Claudius Steinhardt, Hans Schlenker, Wolfgang Burkart, 2022).

面向 OPL / CPLEX 建模问答：线性与整数线性模型、tuple 稀疏建模、模型与数据分离、IBM ILOG Script、流程控制，以及书中的应用案例。

- Zotero collection: `_96_书籍(Books)` in Wang Han Research Group (GID `5839766`)
- Parent item key: `X6ZIR4TN`
- PDF attachment key: `XHKBYF6I`

## 何时使用

Agent 在以下场景应加载本 skill：

- 用 OPL 建立 LP / ILP / MIP 模型
- 用 tuple / tuple set 做稀疏建模（`key`、`with`、slicing）
- 分离 `.mod` 与 `.dat`，或对接 Excel / CSV
- 写 IBM ILOG Script（`execute`、`main`、重复求解、matheuristics）
- 查阅书中覆盖选址、车队规模、运输、收益管理、批量计划等应用结构

## Layout

```
SKILL.md                      — 入口：核心建模心智模型 + 章节/主题索引
chapters/ch01..ch16-*.md      — 分章卡片（建模要点、OPL 模式、takeaways）
glossary.md                   — OPL / Script / CPLEX / 优化术语
patterns.md                   — 可复用建模与实现模式
cheatsheet.md                 — 决策规则、取舍与常见 smell
math/formulas.md              — 典范模型与应用公式（MathJax）
citations/pages.json          — 章节/节/小节页码 + Zotero annotation keys
citations/annotations.json    — Zotero 标注快照
scripts/cite.py               — 生成 zotero:// 深链
scripts/zotero_api.py         — 只读刷新标注（需环境变量 ZOTERO_API_KEY）
HIGHLIGHT-CHECKLIST.md        — 黄/绿/蓝高亮覆盖审计
```

## 高亮导航约定

PDF 中的高亮用于章节/节级深链（`page` 为印刷页码）：

| 颜色 | 含义 | 规模（约） |
|------|------|------------|
| 🟡 yellow | 章级锚点（Ch. 5–16；另有 p.80 `Tuple` 概念书签） | 章级 |
| 🟢 green | 节级锚点 | 47 |
| 🔵 blue | 小节级锚点 | 40 |

示例：

- 章：[📖 Ch. 6, pp. 79–111](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=79&annotation=IDZAIKKF)
- 节：[📖 §6.3 Efficient modeling with tuple sets, p. 95](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=95&annotation=PKT6NX7L)

## 引用与刷新

```bash
# 按印刷页生成链接
python3 scripts/cite.py --page 95

# 列出某一章的全部高亮标题
python3 scripts/cite.py --chapter 6

# 按标题关键字查找
python3 scripts/cite.py --heading slicing

# 列出全部章节页码范围
python3 scripts/cite.py --list
```

从 Zotero 只读刷新本地标注快照（需先设置 `ZOTERO_API_KEY`）：

```bash
python3 scripts/zotero_api.py count
python3 scripts/zotero_api.py refresh
```

## 给 Agent 的用法提示

- 无参数：加载 `SKILL.md` 中的核心 OPL/CPLEX 建模工作流
- 带主题：如 `tuple sets`、`SheetRead`、`LP-and-Fix` → 查 Topic Index，再读对应 chapter card
- 带章节：如 `ch06`、`ch10`、`ch16` → 直接读 `chapters/`
- 代码示例：保持 OPL / IBM ILOG Script 原语法，不要擅自改成 Python 等其他建模语言

## Scope & Limits

本 skill 覆盖 2022 版教材的建模与实现模式层，不逐字复现全部程序清单，也不替代 IBM 官方文档中的版本相关 API / 许可说明。书中以线性与整数线性优化为主；非线性、随机或特殊求解器行为需另行查阅对应资料。

## 安装（Codex / Cursor skill）

```bash
# 推荐：symlink 到个人 skills 目录
ln -sfn "$(pwd)" ~/.codex/skills/Wanghan-CPLEX-BOOK
```
