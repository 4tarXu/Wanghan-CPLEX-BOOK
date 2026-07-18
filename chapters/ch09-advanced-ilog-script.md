# Chapter 9: Selected Features of IBM ILOG Script

[📖 Ch. 9, pp. 173–192](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=173&annotation=VZHXXVVU)

## Core Idea

Advanced Script connects OPL models to text and CSV files, exposes solution information for postprocessing, measures runtime, and changes CPLEX parameters. It is the bridge from a classroom model to a repeatable data/solve/report pipeline.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Selected features of IBM ILOG Script | [p. 173](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=173&annotation=VZHXXVVU) |
| 🟢 section | Input and output with IBM ILOG Script | [p. 174](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=174&annotation=KUYZKI7A) |
| 🔵 subsection | Reading from and writing to text files | [p. 174](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=174&annotation=IKVF3NLM) |
| 🔵 subsection | Reading from CSV files | [p. 176](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=176&annotation=6Y8IPSPZ) |
| 🟢 section | Pre- and Postprocessing | [p. 181](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=181&annotation=T973SQBQ) |
| 🟢 section | Runtime measurement and CPLEX settings | [p. 183](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=183&annotation=558AVYXL) |

## Frameworks Introduced

- **File objects**: use `IloOplInputFile`/`IloOplOutputFile`, check `.exists`, read with `.readline()`, and always `.close()`.
- **Reusable CSV loader**: split lines with `line.split(",")`, ignore comments/empty rows, and pass each parsed record to a callback function.
- **Solution inspection**: query `cplex.getObjValue()`, variable `solutionValue`, `reducedCost`, bounds, and named constraint `dual`/`slack`.
- **Runtime measurement**: `cplex.getCplexTime()` includes OPL work around the solver; `cplex.getDetTime()` isolates deterministic CPLEX ticks and is not a model-building timer.
- **Dynamic settings**: set `cplex.tilim`, `dettilim`, `epgap`, or `epagap` from data-dependent Script logic.

## Code Example

```javascript
execute {
  var fileObject = new IloOplInputFile("demand.csv");
  while (!fileObject.eof) {
    var line = fileObject.readline();
    if (line.length > 0 && line.indexOf("//") != 0) {
      var fields = line.split(",");
      demand[fields[0]] = fields[1];
    }
  }
  fileObject.close();
}

execute {
  writeln("objective=" + cplex.getObjValue());
  cplex.tilim = 10;
}
```

## Worked Example

Case Study 7 reads product and machine data from CSV files, reads an exchange rate from a text file, converts EUR margins to USD in preprocessing, solves the same production model, and reports the objective and runtime. The result matches the earlier case study, demonstrating that external data changed the input boundary, not the model logic.

## Anti-patterns

- **Reading CSV without validating file existence or row shape**: emit a useful error and close the file on every path.
- **Using solver time as total application time**: include preprocessing and postprocessing when comparing end-to-end performance.
- **Inspecting unnamed constraints**: name constraints if you need duals, slacks, or meaningful postprocessing output.

## Key Takeaways

1. Treat I/O as a data contract: validate, parse, assign, and close.
2. Build reusable loaders instead of duplicating CSV loops.
3. Use postprocessing to publish a decision audit trail, not just the objective.
4. Record the time metric and CPLEX stopping settings with every performance experiment.

## Connects To

- **Ch. 5**: supplies Script scope, functions, loops, and OPL mutation.
- **Ch. 7**: Excel is the structured alternative to Script-managed text/CSV.
- **Ch. 10**: a `main` block uses the same model/data objects for repeated solves.
