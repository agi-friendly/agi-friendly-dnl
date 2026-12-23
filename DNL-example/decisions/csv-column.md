---
name: "Can we remove the empty CSV column?"
status: "active"
tags: ["example-dnl", "decision", "csv", "compatibility"]
paths: {}
---

# Can we remove the empty CSV column?

*Fictional design review. The rows and importer below illustrate a compatibility decision. No AI model was evaluated.*

An order contains **3 units** of item P-17 at **19** each. The exporter always leaves the old discount code blank. A reviewer proposes dropping that field.

| Current export | Proposed cleanup |
| --- | --- |
| `P-17,,3,19` | `P-17,3,19` |

The exporter still writes every value the shop uses. Would you approve the cleanup?

## The missing context

The warehouse imports this file without a header. It always reads **column 3 as the quantity** and ignores subsequent fields. Both rows contain a valid integer there.

| Row | 1 · Item | 2 · Skipped | 3 · Quantity read | 4 · Ignored |
| --- | --- | --- | --- | --- |
| Current | P-17 | empty | **3** | 19 |
| Proposed | P-17 | 3 | **19** | — |

## Decision

**Keep the empty second field.** Removing it would make the warehouse pick 19 units for an order of 3, without a parsing error. Add a regression check that reads the exported quantity the way the warehouse does.

Revisit this when all consumers have migrated to a format that identifies fields by name, or when they explicitly support a new version. Verify both sides before retiring the old format.

<details>
<summary>Optional check with Python’s standard library</summary>

From the repository root, run `python3 -m doctest DNL-example/decisions/csv-column.md`. The two results below are executable expectations.

```pycon
>>> import csv
>>> def warehouse_quantity(row):
...     return int(next(csv.reader([row]))[2])
>>> warehouse_quantity("P-17,,3,19")
3
>>> warehouse_quantity("P-17,3,19")
19

```

</details>
