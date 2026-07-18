# CPLEX/OPL Cheatsheet

## Choose the representation

| Situation | Prefer | Reason |
|---|---|---|
| Few indexed scalar values | Array | Direct access and compact code |
| Repeated entities with different attributes | Tuple / tuple set | Relational records and named attributes |
| Dense small matrix | Array | Simple spreadsheet-friendly formulation |
| Sparse compatibility or graph | Tuple set | One variable per feasible option |
| One model, many scenarios | `.mod` + `.dat` | Keep structure stable and vary data |
| Arbitrary file or algorithmic transformation | IBM ILOG Script | Sequential control and I/O |

## Model build order

1. Name sets/ranges and parameters.
2. Declare decision variables with the tightest valid domains.
3. Define named `dexpr` components when they clarify cost/revenue.
4. Check linearity: parameter × variable is fine; variable × variable is not.
5. Name constraints that encode business rules.
6. Solve a tiny hand-checkable instance before scaling data.

## Automatic versus manual structure

| Need | First choice | Manual alternative when needed |
|---|---|---|
| `abs(x)` | OPL automatic linearization | Positive/negative distance variables |
| Binary logic | OPL logical operators | Truth-table-derived inequalities |
| Piecewise linear | `pwlFunction` / `stepFunction` | Convex-combination or x-decomposition formulation |
| Infeasible model | Conflicts + Relaxations tabs | Explicitly inspect named constraints and bounds |

## Performance tells

- If a dense matrix has millions of impossible entries, move to tuple sets.
- If repeated tuple filtering appears in many constraints, build a reusable access structure with slicing.
- If `min`/`max` or logic silently adds many auxiliaries, compare a manual linearization.
- If an `execute` block prints a large uninitialized set, lazy initialization may be doing expensive work.
- If a model is run from a large project repeatedly, compare Studio execution with `oplrun`.

## Flow-control rules

- `execute` is for local preprocessing/postprocessing; `main` is for owning the entire solve sequence.
- In a `main` block: create or reuse a model instance, add data, `generate()`, `cplex.solve()`, inspect values, then prepare the next instance.
- When fixing variables, do it on a fresh instance; a solved model instance is not the right place to mutate integrality bounds.
- A heuristic result is a candidate, not a certificate: validate feasibility in the original model and compare its objective with the exact run when possible.

## Application recognition

| Story signal | Model pattern |
|---|---|
| Every demand point must be near a chosen facility | Set covering |
| Fixed fleet plus expensive outsourcing | Fleet-sizing MIP |
| Locate one warehouse under grid distance | Weighted Manhattan median / `abs` linearization |
| Surplus, shortage, and directed legs | Minimum-cost flow / transshipment |
| Capacity over time and fare classes | Deterministic revenue-management LP |
| Setup, production, inventory, capacity | Capacitated lot-sizing MIP |
