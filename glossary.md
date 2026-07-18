# Glossary

**Aggregate operator** — `sum`, `prod`, `min`, or `max` over a range, set, or tuple set; use to make repeated expressions generic (Ch. 4).

**Big M** — A sufficiently large coefficient used to disable an impossible arc or encode a conditional relationship; tighten it when possible (Ch. 6, Ch. 14).

**Constraint** — A feasibility relation using `==`, `<=`, `>=`, or a logical composition of such relations (Ch. 3, Ch. 8).

**CPLEX** — The optimization engine that solves the generated linear or integer linear model (Ch. 1–2).

**Decision expression (`dexpr`)** — A named algebraic expression of parameters and decision variables, useful for readable objective components without adding a variable (Ch. 3, Ch. 12).

**Decision variable (`dvar`)** — A quantity whose value is chosen by the solver; domains include `int`, `int+`, `float`, `float+`, and `boolean` (Ch. 3).

**Declarative modeling** — Describe the model, objective, and constraints without implementing the optimization algorithm; OPL is declarative (Ch. 3).

**External initialization** — Initializing a declared model element through a `.dat` file, Excel, CSV, or an embedding application, marked by `...` in the model (Ch. 7, Ch. 9).

**Flow control** — Sequential IBM ILOG Script in a `main` block that constructs, solves, and processes one or more model instances (Ch. 10).

**Lazy initialization** — Internal OPL initialization delayed until the element is first used; it can affect values and runtime (Ch. 7).

**Linearization** — Rewriting logic, absolute values, or piecewise-linear structure into a linear model, either automatically by OPL/CPLEX or manually (Ch. 8, Ch. 13).

**Model file (`.mod`)** — OPL source containing declarations, model logic, objective, constraints, and optional Script blocks (Ch. 2–3).

**Postprocessing** — Code executed after the constraints/optimization to report or transform the solution (Ch. 3, Ch. 5, Ch. 9).

**Preprocessing** — Data transformation and validation before the solver sees the model; can use `execute` blocks and derived parameters (Ch. 3, Ch. 9, Ch. 11, Ch. 14).

**Range** — Ordered integer or floating-point interval used as a reusable index set or variable domain (Ch. 4).

**Run configuration** — A Studio object selecting the model, data, and optional settings files that define one model instance (Ch. 2).

**Set covering** — A binary model that chooses covering facilities so every demand point is covered at least once (Ch. 11).

**Tuple** — A typed record combining named attributes of possibly different types; analogous to a row in a relational table (Ch. 6).

**Tuple set** — A set of typed tuples; with keys and `with` links it models sparse relationships while preserving referential integrity (Ch. 6, Ch. 14).

**`forall`** — OPL quantifier that creates one constraint for every valid assignment of its indices, optionally filtered (Ch. 4).

**`main` block** — The one Script block that takes over model execution and makes `generate()`/`solve()` explicit (Ch. 10).

**`SheetConnection` / `SheetRead` / `SheetWrite`** — OPL data-file commands for reading and writing named Excel ranges (Ch. 7).
