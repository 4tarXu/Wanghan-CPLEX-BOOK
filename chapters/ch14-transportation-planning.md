# Chapter 14: Transportation Planning

[📖 Ch. 14, pp. 237–245](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=237&annotation=C9QCNCHX)

## Core Idea

Reposition empty containers through a directed network at minimum cost. The chapter develops a transshipment/minimum-cost-flow model, then improves sparse edge representation with tuples and shows how Floyd–Warshall can transform the network into a transportation model.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Transportation planning | [p. 237](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=237&annotation=C9QCNCHX) |
| 🟢 section | Proposed solution | [p. 237](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=237&annotation=BL3GL4V9) |

## Frameworks Introduced

- **Minimum-cost flow**: `x[i][j]` moves units on edges; flow balance equals supply/demand at each node.
- **Signed supply formulation**: positive `s[i]` means surplus and negative `s[i]` means shortage, collapsing a case distinction into one balance equation.
- **Sparse edge tuples**: define one decision variable per feasible transport edge and avoid variables for nonexistent arcs.
- **Shortest-path preprocessing**: Floyd–Warshall computes all-pairs shortest paths; the resulting complete supply-demand graph supports a transportation formulation.

## Code Example

```opl
tuple TransportOption {
  int node1;
  int node2;
  int cost;
}
{TransportOption} options =
  {<i,j,cost[i][j]> | i,j in nodes: 0 < cost[i][j] < 999999};
dvar int+ x[options];

minimize sum(t in options) x[t] * t.cost;
subject to {
  forall (k in nodes)
    sum(t in options: t.node1 == k) x[t]
    - sum(t in options: t.node2 == k) x[t] == supply[k];
}
```

## Worked Example

The dense matrix formulation uses 49 potential variables, while the tuple-edge formulation uses 24 feasible edges and returns the same objective value, 124,280. A Big M cost blocks nonexistent edges in the matrix version; the tuple version removes them from the model entirely.

## Anti-patterns

- **Treating every matrix position as a real edge**: it creates artificial variables and weakens interpretability.
- **Using an arbitrary Big M without checking scale**: too small permits fake routes; too large may harm numerical behavior.
- **Running Floyd–Warshall inside constraints**: shortest paths are preprocessing; solve only after the transformed data is ready.

## Key Takeaways

1. Write flow balance before writing OPL syntax.
2. Use tuples when the graph is sparse.
3. Distinguish direct-edge flow from shortest-path-transformed transportation flow.
4. Preserve the data contract when writing solution flows back to Excel.

## Connects To

- **Ch. 4**: array-based balance is the generic baseline.
- **Ch. 6**: tuple sets are the scalable edge representation.
- **Ch. 10**: Floyd–Warshall is implemented in Script preprocessing before solve.
