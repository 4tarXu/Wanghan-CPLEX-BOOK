# Chapter 12: Fleet Sizing

[📖 Ch. 12, pp. 219–225](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=219&annotation=D2WTMD3J)

## Core Idea

Choose a fleet size that trades fixed truck cost against variable own-delivery cost and expensive outsourcing on peak days. The model shows how a small number of decision expressions can make cost components readable and how postprocessing can reconstruct derived deliveries.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Fleet sizing | [p. 219](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=219&annotation=D2WTMD3J) |
| 🟢 section | Proposed solution | [p. 220](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=220&annotation=7X9L6VL4) |

## Frameworks Introduced

- **Fixed-capacity plus outsourcing**: `ownTrucks` is a fixed monthly capacity; `outsourcing[d]` absorbs daily demand above that capacity.
- **Decision expressions for accounting**: use `dexpr` for fixed, variable, and forwarding cost totals without introducing extra variables.
- **Postprocessing reconstruction**: after solving, compute `ownDeliveries[d] = deliveries[d] - outsourcing[d]` and write it to Excel.
- **Constraint elimination by monotonicity**: because outsourcing is expensive, a formulation can sometimes omit outsourcing variables and derive `max(0, demand-ownTrucks)` after optimization.

## Code Example

```opl
dvar int+ ownTrucks;
dvar int+ outsourcing[days];
dexpr int fixedCostTotal = card(days) * ownTrucks * fixedCost;
dexpr int varCostTotal = sum(d in days)
  (deliveries[d] - outsourcing[d]) * varCost;
dexpr int forwardCostTotal = sum(d in days)
  outsourcing[d] * forwardCost;

minimize fixedCostTotal + varCostTotal + forwardCostTotal;
subject to {
  forall (d in days)
    ownTrucks + outsourcing[d] >= deliveries[d];
}
```

## Worked Example

The 20-day plan has a cost-optimal fleet of six trucks and total cost USD 21,000. A five-truck fleet outsources many peak deliveries; a six-truck fleet still outsources exceptional demand, such as day 4, while allowing fewer outsourced trips overall.

## Anti-patterns

- **Forcing `ownTrucks + outsourcing[d] == deliveries[d]`**: the model should allow unused owned capacity.
- **Adding variables for every accounting total**: `dexpr` is enough when the quantity is a deterministic expression.
- **Assuming outsourcing is never rational**: fixed fleet cost makes targeted outsourcing optimal on peaks.

## Key Takeaways

1. Fixed capacity and peak outsourcing form a common operational trade-off.
2. Use `>=` coverage constraints when unused capacity is allowed.
3. Keep reporting arrays out of the solve unless they are genuine decisions.

## Connects To

- **Ch. 7**: Excel named ranges supply the demand and cost data.
- **Ch. 8**: the model is a simple alternative to a piecewise cost formulation.
- **Ch. 16**: both models trade fixed setup-type cost against capacity over time.
