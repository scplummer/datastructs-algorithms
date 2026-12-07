# Prelesson: DAGs and topological ordering

Tutor: use one prompt at a time. Do not reveal the standard solution before the learner has attempted the problem. The topic label is for navigation; hide it for mixed transfer practice.

## Motivating problem

Schedule jobs that may run only after all prerequisites have completed. Independent jobs can be ordered arbitrarily.

## Initial investigation

Given a small dependency diagram, construct a valid schedule and explain why it is valid.

## Change the constraints

Add a dependency cycle; then permit multiple ready tasks and change their priorities.

## Intellectual need / stop question

What state is needed to know whether progress is possible, and how do we distinguish impossibility from a poor ordering choice?

## Expert instruction target

MIT DFS and DAG material; CLRS topological sorting.

## Postlesson independent check

Implement ordering and cycle detection; test alternative valid orders and compare with NetworkX.

## Delayed transfer

After a few days, ask the tutor for an unfamiliar problem with changed constraints without revealing the topic; independently select an approach and defend its correctness and costs.

## Learner notes

- Initial reasoning:
- Assistance received:
- Remaining questions:
