# Data Structures and Algorithms

Personal learning workspace for MIT 6.006, CLRS, and deliberate Python software-development practice.

## Layout

- `notes/`: lecture notes, invariants, correctness arguments and complexity analysis. Start with `notes/template.md`.
- [Problem-first prelessons](notes/prelessons/README.md): motivating problems, constraint changes and reading targets before formal instruction.
- `src/dsa/`: reusable implementations, organized by topic.
- `tests/`: correctness, edge cases and eventually property-based tests.
- `exercises/`: independent problem solving (MIT 6.006, CLRS, interview practice).
- [Design patterns notes](notes/design-patterns/README.md) and [practice exercises](exercises/design-patterns/README.md): learn abstractions by comparing solutions to concrete design problems.
- `benchmarks/`: empirical time and memory measurements.
- `applications/`: small, non-proprietary applied examples.

## Getting started

With Python 3.11 or newer, create and activate a virtual environment, then run:

```sh
python -m pip install -e '.[dev]'
python -m pytest
python -m ruff check .
```

## Learning workflow

1. Start with a prelesson: investigate the problem and limitations of a simple approach before consulting MIT notes or CLRS. Study the formal algorithm once the motivating need is clear.
2. Attempt the implementation and correctness/complexity reasoning independently.
3. Test edge cases; compare with a trusted reference where applicable.
4. Use AI for review, debugging help and additional tests after the initial attempt.
5. Record lessons and practical applications; keep reusable implementations separate from scratch exercises.

Start small; add infrastructure only when useful. This repository is public: do not commit employer-owned code, confidential data, or course solutions that are not permitted to be shared. Keep restricted exercise work local.
