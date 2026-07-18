# Chapter 15: Revenue Management

[📖 Ch. 15, pp. 247–256](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=247&annotation=MEHPMU36)

## Core Idea

Use a deterministic linear program to set booking contingents for fare products competing for time-dependent bicycle capacity, then use a `main` block to evaluate online acceptance rules against actual requests.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Revenue Management | [p. 247](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=247&annotation=MEHPMU36) |
| 🟢 section | Proposed solution | [p. 250](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=250&annotation=6RP6C8Z3) |

## Frameworks Introduced

- **Deterministic linear program (DLP)**: choose contingent quantities `x[i]` to maximize revenue, respect daily capacity consumption, and stay within forecast demand.
- **One-time contingent control**: solve the DLP once, accept an incoming request while its fare-specific contingent remains positive, and decrement the contingent after acceptance.
- **Opportunity-cost control**: solve the DLP twice for each request, once with current capacity and once with capacity reduced by the request; accept when revenue is at least the value difference.
- **Main-block simulation**: use actual requests to test strategies against forecast-based decisions.

## Code Example

```opl
dvar int+ x[rates];
maximize sum(i in rates) revenue[i] * x[i];
subject to {
  forall (h in days)
    sum(i in rates) consumption[i][h] * x[i] <= capacity[h];
  forall (i in rates)
    x[i] <= demand[i];
}
```

## Worked Example

RideEasy has five bicycles left for Saturday and six for Sunday, with standard and reduced fare requests arriving backward through 12 micro-periods. The first strategy uses one DLP solve to establish contingents; the second recomputes the opportunity cost of each request. The book's modeling lesson is to separate the generic DLP from the sequential acceptance logic.

## Anti-patterns

- **Using actual demand as the initial DLP forecast**: the control policy should be based on the available forecast, then tested against actual requests.
- **Accepting a request only because capacity exists**: a low-fare request may consume capacity with higher opportunity cost.
- **Mixing the DLP formulation into the request loop**: keep the optimization model reusable and the policy in flow control.

## Key Takeaways

1. A static LP can provide controls for a dynamic request process.
2. Capacity consumption is rate-specific and time-dependent.
3. Opportunity cost is the value of capacity used by the current request.
4. Evaluate a policy by actual realized revenue, not only by the initial LP objective.

## Connects To

- **Ch. 10**: `main` orchestrates repeated DLP solves.
- **Ch. 7**: request forecasts and revenues can be external data.
- **Ch. 16**: both chapters use exact models plus iterative heuristics when the full decision process is expensive.
