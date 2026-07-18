# Chapter 1: Introduction

[📖 Ch. 1, pp. 3–8](zotero://open-pdf/groups/5839766/items/XHKBYF6I?page=3)

## Core Idea

Optimization is the prescriptive layer of decision support. The modeler translates a planning problem into decision variables, an objective, and feasibility restrictions; CPLEX then computes the best model solution, which must still be interpreted and applied in reality.

## Frameworks Introduced

- **Modeling and solving planning and decision-making problems**: separate the design of the mathematical abstraction from the solver's search.
  - **When to use**: whenever a decision has many interacting choices and constraints.
  - **How**: identify controllable decisions, fixed data, performance measure, and feasibility rules; formulate a model; solve; inspect and apply the result.
- **Prescriptive analytics**: connect descriptive/predictive analysis to an optimized recommendation rather than stopping at a forecast.
- **OPL as a descriptive modeling language**: write the optimization structure close to mathematical notation and let CPLEX implement the solution method.

## Key Concepts

- **Decision variable**: a controllable quantity selected by the optimization.
- **Model parameter**: fixed input such as capacity, demand, cost, or resource consumption.
- **Objective function**: the expression to maximize or minimize.
- **Constraint**: a condition every feasible solution must satisfy.
- **Linear model**: an optimization model whose objective and constraints are linear in the decision variables.
- **Model instance**: a model structure combined with a concrete data set.

## Mental Models

- Think of optimization as a loop: model reality, solve the abstraction, assess the result, and revise the abstraction when it omits a decision-relevant rule.
- Prefer generic solver technology when the problem fits a standard linear or integer linear class; spend effort on correct structure and data.
- Keep the distinction between “best within the model” and “best in reality” visible.

## Worked Example

RideEasy's introductory bicycle case chooses production quantities by plant and product, considers demand and machine capacity, and maximizes contribution margin after production and transportation costs. The important modeling move is to expose the coupled decisions instead of choosing a production plan by inspection. The same bicycle context is reused throughout the lessons so each later OPL feature extends a familiar model.

## Key Takeaways

1. Start with the decision, not with the solver syntax.
2. A model is a useful simplification only when omitted details are truly irrelevant to the decision.
3. OPL/CPLEX is most valuable when the model is generic enough to reuse with new data.
4. The book assumes linear and integer linear models and does not teach the internal CPLEX algorithms systematically.

## Connects To

- **Ch. 3**: turns the model/solve distinction into a concrete OPL file.
- **Ch. 11–16**: applies the same translation pattern to canonical OR models.
