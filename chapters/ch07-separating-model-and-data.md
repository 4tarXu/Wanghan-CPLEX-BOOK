# Chapter 7: Separating Model and Data

[📖 Ch. 7, pp. 113–133](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=113&annotation=N4QH8UNE)

## Core Idea

Keep the model structure in `.mod` and supply scenario-specific values through `.dat`, Excel, or another application. This makes one formulation reusable, testable with small data, and suitable for scenario comparisons.

## Highlighted Navigation

| Level | Heading | Citation |
|---|---|---|
| 🟡 chapter | Separating model and data | [p. 113](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=113&annotation=N4QH8UNE) |
| 🟢 section | Internal and external data initialization | [p. 115](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=115&annotation=HBKCTAKQ) |
| 🟢 section | Explicit initialization in data files | [p. 118](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=118&annotation=HSYCRI4T) |
| 🟢 section | Connecting spreadsheet files | [p. 123](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=123&annotation=WXPRKYWC) |
| 🟢 section | Solution of Case Study 5 | [p. 127](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=127&annotation=8SMSQXZJ) |

## Frameworks Introduced

- **External initialization**: declare `int n = ...;` in `.mod`, then assign `n = 2;` in `.dat`.
- **Initialization order**: external values first, `execute` blocks next, and internal expressions lazily when first used.
- **Excel bridge**: `SheetConnection`, `SheetRead`, and `SheetWrite` connect named ranges or cell ranges to OPL elements.
- **Application boundary**: an embedding program can load the model, fill data, execute optimization, and process results through the CPLEX APIs.

## Code Example

```opl
// model.mod
int nRegions = ...;
range regions = 1..nRegions;
float forecast = ...;
int orders[regions] = ...;

// data.dat
nRegions = 5;
forecast = 1.1;
orders = [200, 100, 300, 50, 200];
```

For Excel, the data file uses `SheetConnection sheet("Input.xlsx");`, then assignments such as `orders from SheetRead(sheet, "orders");`.

## Worked Example

Case Study 5 evaluates future production scenarios with a forecast multiplier of 0.8, 0.9, 1.0, 1.1, and 1.2. The same model reads either explicit `.dat` values or named Excel ranges. The 1.0 scenario produces cost 440,500; the important artifact is the reusable scenario boundary, not the particular number.

## Anti-patterns

- **Initializing an element in both `.mod` and `.dat`**: external data is intended for elements marked `...`.
- **Ignoring lazy initialization**: a seemingly harmless `writeln` can force a large derived structure to materialize, and changing a parameter before first use can change its value.
- **Using an oversized Excel range**: cell ranges must match the declared data shape; named ranges are safer when the table grows.

## Key Takeaways

1. Separate structure from values whenever scenarios or external data are expected.
2. Read the initialization order before debugging a surprising value.
3. Use named Excel ranges to make the data file generic.
4. Keep external data contracts explicit and validate them with a small run.

## Connects To

- **Ch. 2**: run configurations bind `.mod` and `.dat`.
- **Ch. 9**: Script reads CSV/text and reports solution metadata.
- **Ch. 10**: the same separation supports automated scenario loops.
