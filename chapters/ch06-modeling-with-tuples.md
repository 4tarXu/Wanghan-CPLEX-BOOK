# Chapter 6: Modeling with Tuples

[📖 Ch. 6, pp. 79–111](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=79&annotation=IDZAIKKF)

## Core Idea

Tuples are OPL's relational data structure: a typed record with named attributes. Tuple sets are especially powerful for sparse compatibility, route, and option data because they generate one variable per feasible record rather than one variable per possible combination.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Modeling with tuples | [p. 79](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=79&annotation=IDZAIKKF) |
| 🟡 concept bookmark | Tuple | [p. 80](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=80&annotation=2A6EMUFF) |
| 🟢 section | Definition, declaration, and initialization | [p. 81](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=81&annotation=BZT65XHL) |
| 🟢 section | Linking tuples | [p. 82](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=82&annotation=2BDKJUJU) |
| 🟢 section | Tuple sets | [p. 85](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=85&annotation=3BRCPV7Y) |
| 🔵 subsection | Key attributes | [p. 89](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=89&annotation=F9Q7N483) |
| 🟢 section | Efficient modeling with tuple sets | [p. 95](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=95&annotation=PKT6NX7L) |
| 🔵 subsection | Slicing | [p. 95](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=95&annotation=3EDXGLRM) |
| 🟢 section | Efficient sparse-matrix case study | [p. 102](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=102&annotation=5CIIQ589) |

## Frameworks Introduced

- **Tuple type versus tuple instance**: define a record schema first, then instantiate values with `<...>`; access attributes with `tuple.attribute`.
- **Linked tuples**: reference `Product` or `Plant` inside another tuple and use `with product in products, plant in plants` to preserve referential integrity.
- **Keys**: identify unique tuple attributes and enable lookup/access structures.
- **Slicing**: iterate only the relevant part of a tuple set, implicitly or with an explicit equality filter.
- **Sparse modeling**: define `dvar` over `productionOptions` rather than over `products × plants` when most combinations are infeasible.

## Code Example

```opl
tuple ProductionOption {
  key Product product;
  key Plant plant;
  float cost;
}

{ProductionOption} options with product in products, plant in plants = ...;
dvar int+ quantity[options];

minimize sum(o in options) quantity[o] * o.cost;
subject to {
  forall (p in products)
    sum(<p,a,c> in options) quantity[<p,a>] >= p.demand;
  forall (a in plants)
    sum(<p,a,c> in options) quantity[<p,a>] <= a.capacity;
}
```

## Worked Example

For 100,000 products and 100 plants, a dense matrix creates 10 million potential variables even though only a small number of production options exist. The book reports a comparison: matrix input/matrix variables took 169 seconds and 6.3 GB; matrix input/tuple variables 146 seconds and 1.3 GB; tuple input/tuple variables 11 seconds and 0.4 GB. The modeling choice, not just the solver setting, dominates the result.

## Anti-patterns

- **Storing foreign keys as strings instead of linked tuple references**: OPL loses referential-integrity checks and readable attribute access.
- **Linking tuple types but not tuple sets**: repeated nested records can silently disagree on attributes.
- **Repeated full tuple-set scans**: build reusable access structures with slicing when the same relationship is queried many times.

## Key Takeaways

1. Model real records as tuples and relationships as tuple sets.
2. Use keys and `with` links to make invalid data fail early.
3. Use tuple-set indexing for sparse variables and aggregates.
4. Choose implicit or explicit slicing for readability; current OPL can optimize both.

## Connects To

- **Ch. 4**: tuple sets complement ranges, arrays, and sets.
- **Ch. 7**: tuple sets can be read directly from `.dat` or Excel.
- **Ch. 14**: graph edges become `TransportOption` tuples.
