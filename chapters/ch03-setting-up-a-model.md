# Chapter 3: Setting Up a Model

[📖 Ch. 3, pp. 23–37](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=23)

## Core Idea

An OPL model file is a declarative program with four core components: parameters, decision variables, objective, and constraints. The sequence matters for preprocessing and postprocessing, while the constraint order inside `subject to` does not change the mathematical model.

## Frameworks Introduced

- **Parameter modularization**: declare named `int`, `float`, and `string` inputs once and reuse them in the objective and constraints.
  - **When to use**: whenever a model will be run with modified demand, capacity, cost, or resource data.
  - **How**: declare with a type, initialize with `=`, use case-sensitive identifiers, and move changing values to `.dat` later if needed.
- **Decision-domain discipline**: use `int+`, `float+`, `boolean`, or explicit bounds to prevent impossible solutions before constraints are generated.
- **Linear objective/constraint test**: parameter × variable is linear; variable × variable and `exp(variable)` are not. OPL may internally linearize selected operators such as `abs`, `minl`, and `maxl`.
- **Named constraints**: label constraints such as `capacity: ...` so the Studio can report them in conflict/relaxation analysis and Script can inspect them.

## Code Example

```opl
int demand[1..2] = [300, 200];
int cm[1..2] = [110, 140];
int capacity[1..3] = [120, 140, 110];
float use[1..2][1..3] = [[0.2, 0.3, 0.5], [0.4, 0.2, 0.5]];
dvar int+ quantity[1..2];

maximize sum(p in 1..2) cm[p] * quantity[p];
subject to {
  forall (m in 1..3)
    sum(p in 1..2) use[p][m] * quantity[p] <= capacity[m];
  forall (p in 1..2)
    quantity[p] <= demand[p];
}
```

## Worked Example

RideEasy Case Study 1 models two bicycle products and three machines. The model maximizes total contribution margin, limits product quantities by demand, and limits machine hours by capacity. The complete case solution in Example 3.16 assembles earlier snippets with `include`, showing how a clear model can be developed incrementally.

## Anti-patterns

- **Using strict `<` or `>` constraints**: linear and integer linear OPL models use `<=`, `>=`, `==`, and `!=` instead.
- **Leaving integer variables unbounded when demand bounds are known**: this can create an unbounded model or a misleading “0E0” display.
- **Mixing preprocessing code into the mathematical constraint block**: keep sequential Script work outside the model's declarative core.

## Key Takeaways

1. Declare every identifier before use and initialize parameters deliberately.
2. Make variable domains as tight as the business meaning allows.
3. Name constraints when their business identity matters.
4. Use `include` and `dexpr` to keep large models readable.

## Connects To

- **Ch. 4**: replaces repeated scalar declarations with generic data structures.
- **Ch. 5**: adds imperative `execute` blocks.
- **Ch. 8**: handles logic and piecewise-linear expressions that need linearization.
