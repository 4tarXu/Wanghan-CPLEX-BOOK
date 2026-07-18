# Modeling Patterns

## Four-part OPL model
**When to use**: Every ordinary linear or integer linear model.
**How**: Declare and initialize parameters; declare `dvar`; define `minimize`/`maximize`; add named constraints inside `subject to`.
**Trade-offs**: Clear and solver-friendly, but sequential data transformations belong in Script blocks.

## Generic index model
**When to use**: Products, machines, regions, periods, or any repeated entity family.
**How**: Define `range`/sets, index arrays by them, then use `sum` and `forall`.
**Trade-offs**: Scales and stays maintainable; array dimension order can affect preprocessing speed.

## Sparse tuple-set model
**When to use**: Only a small fraction of possible product-plant, route, or compatibility pairs is feasible.
**How**: Define typed tuples with `key` attributes, link related tuple sets using `with`, define variables over the tuple set, and aggregate over tuples.
**Trade-offs**: Much lower memory and runtime than dense matrices; requires careful relational modeling.

## Model/data separation
**When to use**: Scenario analysis, external databases, spreadsheets, or repeated runs with one model.
**How**: Put structure in `.mod`, use `...` for external values, and bind `.dat`/Excel data through a run configuration or `SheetRead`.
**Trade-offs**: Reusable and auditable; data-file syntax and initialization order must be tested.

## Manual linearization
**When to use**: Automatic logic/`abs`/PWL reformulation is too large, opaque, or hard to diagnose.
**How**: Introduce auxiliary variables and named linear constraints; for binary logic, derive the inequalities from a truth table.
**Trade-offs**: More modeling work, often fewer variables and better conflict visibility.

## Feasibility diagnosis
**When to use**: CPLEX returns no solution.
**How**: Name every business constraint, inspect Conflicts, then inspect Relaxations and the Engine log. Change the business assumption, not just the first constraint shown.
**Trade-offs**: Finds an actionable cause, but a minimal conflict is not necessarily the only conflict.

## Script pre/postprocessing
**When to use**: Data conversion, text/CSV I/O, result reporting, or status and sensitivity output.
**How**: Put `execute` before the objective for preprocessing and after the constraints for postprocessing; keep local Script variables inside their block.
**Trade-offs**: Flexible and readable; imperative code can hide model state if it mutates OPL data casually.

## Scenario loop in `main`
**When to use**: Solve the same model for a sequence of parameter values.
**How**: Build a model instance, add data, change the data source between iterations, call `generate()` then `cplex.solve()`, and log objective/solution values.
**Trade-offs**: Excellent for sensitivity and simulation; create fresh model instances when fixing or changing model structure.

## Tuple versus matrix decision
**When to use**: Any large compatibility or graph model.
**How**: Use a dense array only when most combinations are meaningful; use a tuple set when feasible arcs/options are sparse.
**Trade-offs**: Tuple sets reduce variables and memory; matrices are sometimes simpler for small, dense data and spreadsheet layouts.

## Relax-and-Fix family
**When to use**: Large MIPs where a good feasible solution is needed faster than a proof of optimality.
**How**: LP-and-Fix fixes integral LP values; Modified LP-and-Fix also rounds positive values above 0.5; Dive-and-Fix fixes the closest fractional variable and re-solves; Relax-and-Fix partitions binaries into rolling groups.
**Trade-offs**: Fast and explainable but can be infeasible or suboptimal; always validate the resulting solution against the original model.
