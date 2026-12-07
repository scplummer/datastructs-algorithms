# Design pattern practice

Start with a simple implementation, add a concrete requirement, compare alternatives, refactor only if justified, and preserve behavior with tests. Attempt initial reasoning and core implementation independently; use AI for critique afterward.

| Exercise | New requirement | Candidate pattern |
|---|---|---|
| Sorting | Switch algorithm without changing benchmark logic | Strategy |
| Graph traversal | Support a second graph representation | Adapter, Iterator |
| Priority queue | Swap implementations under the same behavioral contract | Composition, dependency inversion |
| Benchmark runner | Construct algorithms from configuration | Factory |
| Timing | Measure runtime without modifying algorithm logic | Decorator |
| Expression tree | Treat leaves and nested expressions uniformly | Composite |
| Execution requests | Queue operations independently of execution | Command |
| Workflow | Enforce valid lifecycle transitions | State / FSM |
| Benchmark events | Notify multiple independent consumers | Observer |
| Retrieval pipeline | Replace external data source with a test double | Ports and adapters |

These are prompts, not assignments to complete exhaustively. For each, record a simpler alternative, when the pattern adds needless complexity, and regression tests. Keep restricted coursework and employer materials out of this public repository.
