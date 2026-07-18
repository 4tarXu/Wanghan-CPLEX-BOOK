---
name: Wanghan-CPLEX-BOOK
description: "Knowledge base from 'Decision Optimization with IBM ILOG CPLEX Optimization Studio: A Hands-On Introduction to Modeling with the Optimization Programming Language (OPL)' by Stefan Nickel, Claudius Steinhardt, Hans Schlenker, and Wolfgang Burkart. Use when modeling linear or integer linear decision problems in OPL, structuring sparse data with tuples, separating model and data, using IBM ILOG Script, controlling CPLEX runs, or studying the book's application models."
---

<!-- argument-hint: [topic, chapter number, section, or OPL element] -->

# Decision Optimization with IBM ILOG CPLEX Optimization Studio
**Authors**: Stefan Nickel, Claudius Steinhardt, Hans Schlenker, Wolfgang Burkart | **Year**: 2022 | **PDF pages**: 279 | **Printed pages**: ~281 | **Chapters**: 16 | **Generated**: 2026-07-15

> Source: `_96_书籍(Books)` in the Wang Han Research Group Zotero library (GID `5839766`). Parent item key: `X6ZIR4TN`; PDF attachment key: `XHKBYF6I`.

## How to Use This Skill

- **Without arguments** — load the core OPL/CPLEX modeling workflow.
- **With a topic** — ask about `tuple sets`, `lazy initialization`, `SheetRead`, `logical operators`, `flow control`, `LP-and-Fix`, or an application model; I find the relevant chapter.
- **With a chapter** — ask for `ch03` (basic model), `ch06` (tuples), `ch08` (linearization), `ch10` (flow control), or `ch16` (lot sizing).
- **Browse** — ask "what chapters do you have?" to see the full lesson/application index.

When a topic is not covered in the core section below, read the relevant chapter card before answering. Preserve OPL and IBM ILOG Script syntax exactly in code examples; do not silently translate it into Python or another modeling language.

## Citation Layer

Every chapter and highlighted heading has a clickable Zotero page anchor. The `page` query uses the book's printed page label; the `annotation` query targets the user's highlight when one exists.

- Chapter example: [📖 Ch. 6, pp. 79–111](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=79&annotation=IDZAIKKF)
- Section example: [📖 §6.3 Efficient modeling with tuple sets, p. 95](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=95&annotation=PKT6NX7L)
- Subsection example: [📖 §6.3.1 Slicing, p. 95](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=95&annotation=3EDXGLRM)
- Plain page citation: [📖 p. 230](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=230)

Highlight legend:
- 🟡 yellow = chapter-level anchor; the book has chapter anchors for Ch. 5–16.
- 🟢 green = section-level anchor; 47 annotated sections.
- 🔵 blue = subsection-level anchor; 40 annotated subsections.
- The extra yellow highlight `Tuple` at p. 80 is a concept bookmark inside Ch. 6, not a separate chapter.

Use `python3 scripts/cite.py --help` to print URLs, look up highlighted headings, or list the complete hierarchy. `citations/pages.json` contains the page and annotation mapping; `citations/annotations.json` is the normalized Zotero snapshot.

## Core Frameworks & Mental Models

### 1. Model, solve, apply
Treat optimization as a decision-support pipeline: simplify reality into an optimization model, solve it with a generic engine, then transfer the decision variables back into the planning context. The book's key practical claim is that modern solvers often make modeling quality more important than hand-coding a custom algorithm. Start by asking what can be decided, what is fixed input, what must be optimized, and what makes a solution feasible. [📖 Ch. 1, pp. 3–8](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=3)

### 2. The four-part OPL model file
Build a model in this order: declare/initialize model parameters, declare decision variables, define the objective, and define constraints inside `subject to { ... }`. Statements before the objective are preprocessing; statements after the constraints are postprocessing. This order is a modeling contract: use parameters to describe the instance, variables to express decisions, the objective to express preference, and constraints to express feasibility. [📖 Ch. 3, pp. 23–34](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=23)

### 3. Declarative OPL, imperative Script
Use OPL to state what the optimization problem is; use IBM ILOG Script when sequential work is needed: data preparation, file I/O, result reporting, CPLEX settings, or repeated model solves. A script variable is local to its block, while an OPL data element can be shared across blocks. Keep preprocessing and postprocessing visibly separate from the mathematical model. [📖 Ch. 5, pp. 61–77](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=61&annotation=VFEY6NPI)

### 4. Generic modeling beats duplicated equations
Ranges define reusable index domains; arrays store homogeneous indexed values; sets describe collections; `sum`, `min`, `max`, `prod`, and `forall` turn repeated equations into generic formulations. If the number of products, machines, regions, or periods changes, a good model should need data changes rather than copied constraints. Align array dimension order with the access order used in aggregate expressions when preprocessing performance matters. [📖 Ch. 4, pp. 39–60](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=39)

### 5. Tuples are relational data, not decorative syntax
Use a tuple type when one record combines attributes of different types, and use tuple sets when the model contains sparse compatibilities, routes, options, or relationships. Link tuple sets with `with` and `key` attributes so OPL can preserve referential integrity and expose readable paths such as `opt.plant.name`. A tuple set can remove millions of impossible variables from a dense matrix model. [📖 Ch. 6, pp. 79–111](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=79&annotation=IDZAIKKF)

### 6. Data is a first-class model boundary
Separate `.mod` structure from `.dat` values when the same model must run on scenarios or external data sources. Use `...` for externally initialized elements, `SheetConnection`/`SheetRead`/`SheetWrite` for Excel, and IBM ILOG Script for arbitrary files such as CSV. Remember the initialization order: external initialization, `execute` blocks, and lazy internal initialization when a value is first used. [📖 Ch. 7, pp. 113–133](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=113&annotation=N4QH8UNE)

### 7. Express structure explicitly when it affects the solver
OPL can internally linearize logical expressions, `abs`, `min`, `max`, and piecewise-linear functions. This is convenient, but it may add variables and constraints, and logical constraints are not fully visible in the Conflicts tab. Use direct linearization when the structure is simple, when runtime is sensitive, or when the formulation must be explicit for explanation and debugging. [📖 Ch. 8, pp. 135–171](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=135&annotation=N36NBWTJ)

### 8. Turn infeasibility into information
Name constraints. When a model is infeasible, use the Conflicts tab to find a minimal incompatible subset and the Relaxations tab to see a minimum change that can restore feasibility. Treat a relaxation as a diagnostic proposal, not as permission to weaken the business rule blindly. [📖 §8.3 Conflicts and relaxations, p. 160](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=160&annotation=2ZYYLGT6)

### 9. Main blocks make CPLEX a subroutine
Use a `main { ... }` block when one run must generate and solve several model instances or embed optimization inside a larger procedure. This supports scenario sweeps, matheuristics, custom branch-and-bound/cutting-plane/branch-and-price ideas, and decomposition. A main block takes over the execution flow, so call `generate()` and `cplex.solve()` explicitly. [📖 Ch. 10, pp. 193–209](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=193&annotation=NDUFQICI)

### 10. Application models are translations of structure
The six application studies are not isolated recipes. They show how to recognize canonical structures: set covering for facility coverage, capacity outsourcing for fleet sizing, weighted Manhattan distance for location, minimum-cost flow for transportation, deterministic LP controls for revenue management, and capacitated lot sizing with MIP heuristics. First identify the structure, then choose arrays or tuples, and only then write OPL.

## Chapter Index

| # | Title | Highlight navigation | Card |
|---|---|:---:|---|
| [ch01](chapters/ch01-introduction.md) | Introduction | ⬜ | model/solve, prescriptive analytics |
| [ch02](chapters/ch02-studio-primer.md) | IBM ILOG CPLEX Optimization Studio—A primer | ⬜ | projects, run configurations, `oplrun` |
| [ch03](chapters/ch03-setting-up-a-model.md) | Setting up a model | ⬜ | parameters, variables, objective, constraints |
| [ch04](chapters/ch04-data-structures-and-opl.md) | Data structures and related OPL language elements | 🟢×7 | ranges, arrays, sets, aggregates, `forall` |
| [ch05](chapters/ch05-ilog-script-basics.md) | Introduction to IBM ILOG Script | 🟡🟢×5 | execute blocks, scope, loops, functions |
| [ch06](chapters/ch06-modeling-with-tuples.md) | Modeling with tuples | 🟡×2 🟢×7 🔵×13 | tuple sets, keys, slicing, sparse matrices |
| [ch07](chapters/ch07-separating-model-and-data.md) | Separating model and data | 🟡🟢×9 | `.dat`, lazy init, Excel |
| [ch08](chapters/ch08-opl-and-cplex-features.md) | Selected features of OPL and CPLEX Optimization Studio | 🟡🟢×3 🔵×11 | logic, PWL, conflicts |
| [ch09](chapters/ch09-advanced-ilog-script.md) | Selected features of IBM ILOG Script | 🟡🟢×5 🔵×2 | files, CSV, postprocessing, settings |
| [ch10](chapters/ch10-flow-control.md) | Flow control with ILOG Script | 🟡🟢×5 | `main`, repeated solves, matheuristics |
| [ch11](chapters/ch11-covering-location-planning.md) | Covering location planning | 🟡🟢×1 | set covering |
| [ch12](chapters/ch12-fleet-sizing.md) | Fleet sizing | 🟡🟢×1 | outsourcing and fixed capacity |
| [ch13](chapters/ch13-location-planning.md) | Location planning | 🟡🟢×1 | Manhattan distance, median |
| [ch14](chapters/ch14-transportation-planning.md) | Transportation planning | 🟡🟢×1 | transshipment, tuple edges, Floyd–Warshall |
| [ch15](chapters/ch15-revenue-management.md) | Revenue Management | 🟡🟢×1 | deterministic LP and opportunity cost |
| [ch16](chapters/ch16-lot-sizing.md) | Lot sizing | 🟡🟢×1 | CLSP, LP-and-Fix, Relax-and-Fix |

## Topic Index

- **Absolute value / Manhattan distance** → ch13
- **Aggregate operators** → ch04
- **Arrays** → ch04, ch07
- **Application models** → ch11–ch16
- **Conflicts and relaxations** → ch08
- **CPLEX settings** → ch09
- **CSV** → ch09
- **Data files / `.dat`** → ch02, ch07
- **Decision expressions / `dexpr`** → ch03, ch12
- **Excel / `SheetRead` / `SheetWrite`** → ch07, ch12, ch14
- **Flow control / `main`** → ch10, ch15, ch16
- **Floyd–Warshall** → ch14
- **IBM ILOG Script** → ch05, ch09, ch10
- **Lazy initialization** → ch07
- **Logical operators / linearization** → ch08
- **Lot sizing / CLSP** → ch16
- **Minimum-cost flow / transshipment** → ch14
- **Model and data separation** → ch07
- **OPL model file** → ch03
- **Piecewise-linear functions** → ch08
- **Postprocessing / reduced cost / dual / slack** → ch09
- **Ranges / sets / `forall` / `sum`** → ch04
- **Revenue management / DLP** → ch15
- **Run configuration / `oplrun`** → ch02
- **Scenario analysis** → ch07, ch10
- **Set covering** → ch11
- **Sparse modeling** → ch06, ch14
- **Tuples / tuple sets / `key` / `with` / slicing** → ch06, ch07
- **Variable fixing heuristics** → ch10, ch16

## Supporting Files

- [glossary.md](glossary.md) — OPL, Script, CPLEX, and optimization terms.
- [patterns.md](patterns.md) — reusable modeling and implementation patterns.
- [cheatsheet.md](cheatsheet.md) — decision rules, trade-offs, and solver-facing smells.
- [math/formulas.md](math/formulas.md) — canonical models and application equations in MathJax-compatible blocks.
- [HIGHLIGHT-CHECKLIST.md](HIGHLIGHT-CHECKLIST.md) — yellow/green/blue coverage audit.
- [citations/pages.json](citations/pages.json) — chapter, section, subsection, and annotation keys.
- [scripts/cite.py](scripts/cite.py) — page and heading citation helper.
- [scripts/zotero_api.py](scripts/zotero_api.py) — read-only refresh helper; uses `ZOTERO_API_KEY` from the environment.

## Scope & Limits

This skill covers the 2022 book and its highlighted navigation at a modeling and implementation-pattern level. It does not reproduce every program listing or the full CPLEX parameter catalog, and it does not replace current IBM documentation for version-specific APIs or licensing. The book is centered on linear and integer linear optimization; for nonlinear, stochastic, or specialized solver behavior, pair this skill with the appropriate mathematical and software documentation.
