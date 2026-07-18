# Chapter 8: Selected Features of OPL and CPLEX Optimization Studio

[📖 Ch. 8, pp. 135–171](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=135&annotation=N36NBWTJ)

## Core Idea

The chapter extends linear modeling with logical operators, piecewise-linear functions, and infeasibility diagnostics. OPL makes these features compact, but the modeler must understand the linearization, auxiliary variables, and solver views they create.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Selected features of OPL and CPLEX Optimization Studio | [p. 135](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=135&annotation=N36NBWTJ) |
| 🟢 section | Modeling with logical operations | [p. 137](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=137&annotation=GCPGZL36) |
| 🔵 subsection | Logical operators in OPL | [p. 137](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=137&annotation=FV53UVUE) |
| 🔵 subsection | Conversion into linear constraints | [p. 144](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=144&annotation=B43N3BJZ) |
| 🟢 section | Piecewise linear functions | [p. 147](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=147&annotation=BYXSTLZD) |
| 🟢 section | Conflicts and relaxations | [p. 160](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=160&annotation=2ZYYLGT6) |

## Frameworks Introduced

- **Truth-table logic**: OPL supports `!`, `&&`, `||`, `!=`, `=>`, and `==`; use parentheses generously because precedence can surprise readers.
- **Manual binary linearization**: implication `x1 => x2` becomes `x1 <= x2`; conjunction requires `x1+x2==2`; exclusive-or requires `x1+x2==1`.
- **Piecewise-linear encoding**: use `pwlFunction`/`stepFunction` when convenient; for explicit control use convex combinations or x-decomposition with binary activation variables.
- **Convex/concave special cases**: a globally convex cost minimized, or globally concave utility maximized, may need fewer binaries and constraints.
- **Conflicts versus relaxations**: Conflicts returns a minimal incompatible subset of named constraints; Relaxations proposes changes to constraints or variable domains.

## Code Example

```opl
dvar boolean order[1..3];
subject to {
  (order[3] == 1) => ((order[1] == 1) && (order[2] == 1));
  // Equivalent linear form:
  order[3] <= order[1];
  order[3] <= order[2];
}
```

## Worked Example

The major-customer case uses minimum/maximum quantities, packaging thresholds, machine restructuring, and quantity-dependent delivery costs. The model is a useful stress test: logic expresses conditional order requirements, piecewise costs model threshold jumps, and Conflicts/Relaxations help distinguish an impossible order from a coding error.

## Anti-patterns

- **Assuming `==` always means numerical equality**: in a logical context it is equivalence; the book gives a dedicated comparison example.
- **Leaving every automatic reformulation opaque**: inspect Statistics and compare a hand-linearized formulation when runtime matters.
- **Treating a relaxation as a business decision**: it is a diagnostic minimum-change suggestion, not proof that a rule should be weakened.

## Key Takeaways

1. Derive logical formulations from truth tables and validate every allowed assignment.
2. Use named constraints so infeasibility analysis can identify business rules.
3. Choose the PWL formulation that matches the function shape and objective direction.
4. Report whether a result is exact, relaxed, or merely feasible.

## Connects To

- **Ch. 3**: all logical and PWL features ultimately support the four-part model file.
- **Ch. 9**: Script can inspect solver status and CPLEX settings.
- **Ch. 13**: Manhattan distance demonstrates manual versus automatic absolute-value linearization.
