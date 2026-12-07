# Prelesson: Hash tables and dictionaries

Tutor: use one prompt at a time. Do not reveal the standard solution before the learner has attempted the problem. The topic label is for navigation; hide it for mixed transfer practice.

## Motivating problem

A stream of arbitrary string identifiers must support frequent membership and lookup queries, without needing ordered traversal.

## Initial investigation

Compare sequential search and keeping records sorted. Consider mapping identifiers to bounded storage locations.

## Change the constraints

Identifiers collide; arrivals increase; deletion is required; some inputs may be adversarial.

## Intellectual need / stop question

What information is necessary to locate a record, and what guarantees depend on input or hashing assumptions?

## Expert instruction target

MIT hashing lecture; CLRS hash tables.

## Postlesson independent check

Explain expected versus worst-case cost, collision handling and load; implement and test a representative scheme.

## Delayed transfer

After a few days, ask the tutor for an unfamiliar problem with changed constraints without revealing the topic; independently select an approach and defend its correctness and costs.

## Learner notes

- Initial reasoning:
- Assistance received:
- Remaining questions:
