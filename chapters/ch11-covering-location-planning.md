# Chapter 11: Covering Location Planning

[📖 Ch. 11, pp. 211–217](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=211&annotation=IN96Z43E)

## Core Idea

Choose the minimum number of stations so every district is within a walking-time threshold of at least one selected station. The chapter shows both an assignment formulation and a smaller set-covering formulation.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Covering location planning | [p. 211](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=211&annotation=IN96Z43E) |
| 🟢 section | Proposed solution | [p. 212](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=212&annotation=Z56XT62U) |

## Frameworks Introduced

- **Facility assignment formulation**: binary `y[i]` opens a station and binary `x[i][j]` assigns district `j` to station `i`; link assignment to opening and enforce distance eligibility.
- **Set-covering reduction**: precompute `coverage[i][j] = 1` when `t[i][j] <= 20`, then use only `y[i]` and one coverage constraint per district.
- **Preprocessing as model simplification**: transform distance data into coverage data before optimization when the assignment itself is irrelevant.

## Code Example

```opl
int coverage[districts][districts] =
  [i:[j:1] | i,j in districts: walkingTime[i][j] <= 20];
dvar boolean station[districts];
minimize sum(i in districts) station[i];
subject to {
  forall (j in districts)
    sum(i in districts) coverage[i][j] * station[i] >= 1;
}
```

## Worked Example

For six San Francisco districts and a 20-minute threshold, the optimal station vector is `[0 1 0 1 1 0]`, placing stations in districts 2, 4, and 5. The assignment version has 42 binary variables; the set-covering version has only six station variables and returns the same selected locations.

## Anti-patterns

- **Keeping assignment variables when only coverage matters**: it increases model size without improving the decision.
- **Hard-coding each eligible pair**: derive coverage from the distance matrix so the threshold remains data-driven.

## Key Takeaways

1. Ask whether the model needs the assignment or only the coverage decision.
2. Generate binary coverage parameters in preprocessing when they are deterministic.
3. Recognize set covering whenever every demand point needs at least one chosen facility.

## Connects To

- **Ch. 4**: generic indexed arrays create `coverage`.
- **Ch. 8**: data transformations and explicit linear constraints remain solver-visible.
- **Ch. 13**: contrasts a coverage objective with a weighted-distance objective.
