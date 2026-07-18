# Chapter 16: Lot Sizing

[📖 Ch. 16, pp. 257–273](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=257&annotation=WZTCY5WA)

## Core Idea

The capacitated lot-sizing problem balances setup, production, and inventory costs over time while meeting demand through production and stock. The chapter then uses `main` blocks to test LP-based fixing and relaxation heuristics against the exact MIP.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Lot sizing | [p. 257](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=257&annotation=WZTCY5WA) |
| 🟢 section | Proposed solution | [p. 260](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=260&annotation=GJ97JGL4) |

## Frameworks Introduced

- **Capacitated lot-sizing problem (CLSP)**: binary `z[t]` opens production, `q[t]` is quantity, and `i[t]` is inventory; inventory balance carries demand through time.
- **LP-and-Fix**: relax binaries, solve, fix variables whose LP values are already 0 or 1, and solve the resulting MIP.
- **Modified LP-and-Fix**: fix zeros to 0 and values above 0.5 to 1; faster, but more likely to make the residual model infeasible.
- **Dive-and-Fix**: fix integral values, choose the closest fractional binary, round it, and re-solve the LP relaxation iteratively.
- **Relax-and-Fix**: partition binaries into groups, keep a moving window integral, fix completed groups, and continue through the horizon.

## Code Example

```opl
dvar boolean z[periods];
dvar float+ inventory[0..nPeriods];
dvar float+ quantity[periods];
minimize sum(t in periods)
  (setupCost[t] * z[t] + holdingCost[t] * inventory[t]
   + productionCost[t] * quantity[t]);
subject to {
  inventory[0] == 0;
  forall (t in periods)
    inventory[t] == inventory[t-1] + quantity[t] - demand[t];
  forall (t in periods)
    quantity[t] <= capacity[t] * z[t];
}
```

## Worked Example

The 20-period CycleMe instance has zero initial inventory, time-varying capacities, setup costs, production costs, and holding costs. The exact model provides the benchmark; the four heuristics are evaluated by total cost and feasibility. The book explicitly warns that a heuristic can produce an invalid solution, so validation against the original constraints is mandatory.

## Anti-patterns

- **Calling a rounded LP solution optimal**: it is a heuristic candidate until the original MIP is solved or a valid bound proves otherwise.
- **Fixing variables on the same solved instance**: create a second model/CPLEX instance for the fixed run.
- **Ignoring inventory indexing**: include `i[0]` explicitly so the initial condition is separate from the planning periods.

## Key Takeaways

1. Setup decisions create the fixed-charge structure that makes lot sizing difficult.
2. LP relaxation is useful as a guide, not as an automatic integer solution.
3. Fixing more variables accelerates later solves but increases infeasibility risk.
4. Report feasibility, cost, and comparison with the exact model for every heuristic.

## Connects To

- **Ch. 10**: all heuristics are flow-control procedures around generated model instances.
- **Ch. 12**: fixed capacity decisions and outsourcing are another fixed-charge trade-off.
- **Ch. 8**: named constraints and diagnostics help explain an infeasible fixed subproblem.
