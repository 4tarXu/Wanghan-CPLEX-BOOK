# Chapter 5: Introduction to IBM ILOG Script

[📖 Ch. 5, pp. 61–77](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=61&annotation=VFEY6NPI)

## Core Idea

IBM ILOG Script is an embedded imperative language, derived from JavaScript, that complements declarative OPL. Use it for sequential preprocessing, reporting, loops, conditionals, string manipulation, and simple changes to OPL data; use OPL for the optimization structure.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Introduction to IBM ILOG Script | [p. 61](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=61&annotation=VFEY6NPI) |
| 🟢 section | Structure and basic language elements | [p. 62](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=62&annotation=QJWYIKE5) |
| 🟢 section | OPL data elements and Script variables | [p. 64](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=64&annotation=SLGWZ74Z) |
| 🔵 subsection | Control structures | [p. 66](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=66&annotation=VNQ2WDZ4) |
| 🔵 subsection | String processing | [p. 71](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=71&annotation=5RAXE6M4) |

## Frameworks Introduced

- **`execute` phases**: blocks before the objective run in preprocessing; blocks after the constraints run in postprocessing; no `execute` block belongs between objective and constraints.
- **Two namespaces**: OPL data elements are shared with the surrounding model and can be modified from Script; Script variables are local to their block and dynamically typed.
- **Sequential control**: `if`/`else`, `for` over sets/ranges, counted `for`, and `while` implement procedural transformations.
- **Reusable Script functions**: define `function name(args) { ... return value; }` in one block and call it later.

## Code Example

```javascript
execute {
  var total = 0;
  for (var p in products) {
    total += demand[p];
    writeln("Product: " + p + " demand: " + demand[p]);
  }
  writeln("Total demand: " + total);
}

execute {
  writeln("Optimal objective: " + cplex.getObjValue());
}
```

## Worked Example

Case Study 3 converts contribution margins from EUR to USD before optimization, then prints the objective and production quantity after optimization. The pattern is deliberately simple: loop over an OPL set to mutate an OPL array before solving, then loop over the same set to report solution values after solving.

## Anti-patterns

- **Expecting a Script variable to exist in a later block**: declare shared state as an OPL data element instead.
- **Using IBM ILOG Script operators as if they were OPL operators**: `^`, `div`, and some string/array operations have different semantics.
- **Doing algorithmic optimization in `execute` by default**: let CPLEX solve the declared model unless a real sequential procedure is required.

## Key Takeaways

1. Use `execute` to prepare and publish, not to obscure the mathematical model.
2. `Opl.card(set)` and `set.size` are examples of cross-language access patterns.
3. Close loops and functions with explicit scopes; local variables are not model parameters.
4. Use `writeln` as a lightweight trace while debugging a model.

## Connects To

- **Ch. 9**: adds file I/O, CSV readers, solver settings, and result properties.
- **Ch. 10**: uses `main` for repeated model solves and flow control.
