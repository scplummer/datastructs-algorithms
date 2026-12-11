# Data structures

## Arrays

### Dynamic arrays

A dynamic array stores references in contiguous slots. Its **size** is the number of occupied slots, and its **capacity** is the total number of slots. The occupied slots start at index `0`, with any unused slots at the end.

| Operation | Cost | Why |
|---|---|---|
| Read at index `i` |`\Theta(1)` | The index gives the slot directly. |
| Append | `\Theta(1)` amortized, `\Theta(n)` on a resize | Write into the next free slot. If the array is full, allocate a larger array and copy the existing references. |
| Insert at index `i` | `\Theta(n)` near the front | Shift the `n - i` references at and after `i` one slot to the right to preserve order. |

**Why double the capacity?** When an 8-slot array fills, growing it to 16 slots costs 8 copies. After adding the ninth `(n+1)` record, seven `(n-1)` more appends fit before the next resize. Adding just one slot at a time would force a copy on every append. With doubling, the total number of copies over a sequence of appends grows linearly.

**When I’d use it.** A dynamic array fits the experiment log when most operations are indexed reads or appends and late insertions are rare. If middle insertions become frequent and I already have a reference to the preceding node, a singly linked list can insert with two link updates. Reading by index then requires following links from the head.