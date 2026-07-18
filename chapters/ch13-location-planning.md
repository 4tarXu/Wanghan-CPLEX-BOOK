# Chapter 13: Location Planning

[📖 Ch. 13, pp. 227–235](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=227&annotation=IMP6N6KW)

## Core Idea

Locate one warehouse to minimize demand-weighted Manhattan delivery cost. The chapter compares OPL's automatic `abs()` linearization, manual distance variables, and a direct weighted-median algorithm implemented in Script.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Location planning | [p. 227](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=227&annotation=IMP6N6KW) |
| 🟢 section | Proposed solution | [p. 227](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=227&annotation=N2KBNSMP) |

## Frameworks Introduced

- **Manhattan / L1 distance**: sum absolute x and y coordinate differences rather than Euclidean distance.
- **Automatic linearization**: minimize a weighted sum containing `abs(storeCoord - warehouseCoord)`.
- **Manual absolute-value linearization**: use distance variables with two lower-bound inequalities; minimization makes them tight.
- **Weighted median**: sort store coordinates on each axis and choose the first coordinate whose cumulative demand reaches half the total demand.

## Code Example

```opl
dvar int coordWarehouse[axes];
minimize deliveryCost * sum(s in stores, a in axes)
  demand[s] * abs(coordStore[s][a] - coordWarehouse[a]);
```

Manual form:

```opl
dvar int+ distance[stores][axes];
subject to {
  forall (s in stores, a in axes) {
    coordStore[s][a] - coordWarehouse[a] <= distance[s][a];
    coordWarehouse[a] - coordStore[s][a] <= distance[s][a];
  }
}
```

## Worked Example

For stores A–D with demands 70, 40, 60, and 30, the model returns warehouse coordinates `(4, 6)` and weekly cost USD 16,950. Sorting coordinates and applying the demand threshold yields the same answer without a solver; the delivery cost coefficient does not affect the optimal coordinates when it is common and positive.

## Anti-patterns

- **Using Euclidean distance while describing Manhattan streets**: the metric changes the model class and solution.
- **Assuming an auxiliary distance variable equals the absolute difference without an objective**: the two inequalities only make it a lower bound; minimization makes it exact.
- **Using a generic solver when a proven weighted-median shortcut is sufficient**: prefer the direct algorithm when its assumptions hold.

## Key Takeaways

1. Choose the distance metric from the physical network, not from habit.
2. Automatic linearization is convenient; manual linearization exposes model size.
3. Weighted medians give an exact direct solution for one-dimensional L1 location.

## Connects To

- **Ch. 8**: `abs` is an example of automatic versus manual reformulation.
- **Ch. 11**: coverage minimizes facility count, while this model minimizes weighted distance.
