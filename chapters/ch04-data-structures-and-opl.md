# Chapter 4: Data Structures and Related OPL Language Elements

[📖 Ch. 4, pp. 39–60](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=39)

## Core Idea

Ranges, arrays, sets, aggregate operators, and `forall` turn a one-off model into a generic model. The best formulation changes data cardinalities in one place and lets indices generate the corresponding variables, objective terms, and constraints.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟢 section | Ranges | [p. 40](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=40&annotation=KHDXUB3B) |
| 🟢 section | Arrays | [p. 41](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=41&annotation=2576VTY5) |
| 🔵 subsection | Multidimensional arrays | [p. 43](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=43&annotation=UAZSJS9U) |
| 🟢 section | Sets | [p. 46](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=46&annotation=L8P9UBYR) |
| 🟢 section | Aggregate operators | [p. 51](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=51&annotation=INR8VV3H) |
| 🟢 section | The forall-quantifier | [p. 54](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=54&annotation=QUCAVNPU) |

Other blue anchors cover array initialization/access, placeholders and filters, set initialization/operations, and `sum`/`prod`/`min`/`max`; see `citations/pages.json` for the complete list.

## Frameworks Introduced

- **Named ranges**: `range products = 1..nProducts;` creates a reusable domain for variables, arrays, and aggregates.
- **Explicit versus generic arrays**: explicit arrays list values; generic arrays use an index placeholder such as `int capacity[m in machines] = 100*m;`.
- **Sets as index/data collections**: use sets when values are not naturally consecutive integers or when membership and set operations matter.
- **Aggregate operators**: `sum`, `prod`, `min`, and `max` express repeated arithmetic; `prod` must not include decision variables because that would be nonlinear.
- **`forall`**: instantiate a family of similar constraints and allow filters to restrict valid combinations.

## Code Example

```opl
int nProducts = 3;
int nMachines = 3;
range products = 1..nProducts;
range machines = 1..nMachines;
int cm[products] = [110, 140, 156];
float use[products][machines] = [[0.2,0.3,0.5],[0.4,0.2,0.5],[0.3,0.6,0.7]];
dvar int+ quantity[products];

maximize sum(p in products) cm[p] * quantity[p];
subject to {
  forall (m in machines)
    sum(p in products) use[p][m] * quantity[p] <= capacity[m];
}
```

## Worked Example

Case Study 2 adds product U-C and anticipates future products/machines. The generic model replaces separate variables and constraints with arrays indexed by `products` and `machines`; changing `nProducts`, arrays, and data is enough to extend the instance.

## Anti-patterns

- **Copying one constraint per product/machine**: it loses genericity and makes extensions error-prone.
- **Using a generic `min`/`max` without checking model size**: automatic linearization may add auxiliary variables; manual linearization can be smaller.
- **Ignoring array memory order**: align aggregate iteration with the inner array dimension when preprocessing over large arrays.

## Key Takeaways

1. Ranges, arrays, and sets are modeling abstractions, not merely syntax conveniences.
2. `sum` plus `forall` is the standard path from a scalar equation to a scalable family.
3. Use filters to express eligibility directly in the index expression.
4. Empty aggregate behavior matters: `sum` returns 0 and `prod` returns 1 on empty domains.

## Connects To

- **Ch. 6**: tuple sets provide the relational/sparse alternative to arrays.
- **Ch. 7**: all these data structures can be initialized externally.
- **Ch. 11–14**: application models reuse ranges, arrays, and `forall`.
