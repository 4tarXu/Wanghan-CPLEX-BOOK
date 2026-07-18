# Chapter 10: Flow Control with ILOG Script

[📖 Ch. 10, pp. 193–209](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=193&annotation=NDUFQICI)

## Core Idea

A `main` block turns CPLEX from a one-shot run into a subroutine inside a sequential algorithm. Use it to solve scenarios, feed outputs into later instances, implement matheuristics, or coordinate master/subproblem models.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Flow control with ILOG Script | [p. 193](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=193&annotation=NDUFQICI) |
| 🟢 section | Overview and use cases | [p. 195](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=195&annotation=NDVMSCUS) |
| 🟢 section | Accessing model and data files | [p. 196](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=196&annotation=B2IJAN26) |
| 🟢 section | Solution of Case Study 8 | [p. 200](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=200&annotation=WI95EF4T) |
| 🟢 section | Further implementation examples | [p. 204](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=204&annotation=DF7EYRCY) |

## Frameworks Introduced

- **Explicit solve lifecycle**: create `IloOplModelSource`, `IloOplModelDefinition`, and `IloOplModel`; add data; call `generate()`; call `cplex.solve()`; inspect the instance.
- **One main block owns execution**: when present, the main block controls the full run; an empty main block does not solve the default model automatically.
- **Scenario loop**: retain the model definition/data, change a data element, create a fresh instance, generate, solve, and log.
- **Matheuristic/decomposition host**: use model outputs to fix variables, generate cuts, or update a master/subproblem in the next iteration.

## Code Example

```javascript
main {
  var source = new IloOplModelSource("model.mod");
  var def = new IloOplModelDefinition(source);
  var data = new IloOplDataSource("scenario.dat");
  var modelInstance = new IloOplModel(def, cplex);
  modelInstance.addDataSource(data);

  for (var forecast = 0.8; forecast < 1.3; forecast += 0.1) {
    data.forecast = forecast;
    modelInstance.generate();
    if (cplex.solve())
      writeln("forecast=" + forecast + " objective=" + cplex.getObjValue());
  }
}
```

## Worked Example

Case Study 8 re-solves the production model for forecast values 0.8 through 1.2. The solution loop stores the current model definition and data, creates a new `IloOplModel`, changes `forecast` through the data source, and repeats. The book explicitly notes that model parameters should be changed through the data source rather than by casually assigning to the model instance.

## Anti-patterns

- **Calling `solve()` without `generate()`**: the CPLEX instance needs a current generated model.
- **Mutating a solved instance when a fresh instance is required**: new instances are safer for changed data, fixed values, or changed relaxations.
- **Using `main` for ordinary preprocessing**: an `execute` block is simpler when only one model solve is needed.

## Key Takeaways

1. A `main` block is an execution controller, not merely another `execute` block.
2. Use explicit model/data objects when the model is external or repeated.
3. Scenario, branch-and-bound, cutting-plane, branch-and-price, decomposition, and matheuristic ideas fit the same generate/solve/inspect loop.
4. Record every parameter value and objective value from a repeated run.

## Connects To

- **Ch. 9**: supplies file, status, timing, and settings APIs.
- **Ch. 15**: uses main blocks to implement reservation-control strategies.
- **Ch. 16**: implements LP-and-Fix, Dive-and-Fix, and Relax-and-Fix heuristics.
