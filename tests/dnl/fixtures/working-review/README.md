# Label exporter

- Type: recurring
- DNL Status: not-ready
- Mission: Review the export guide against the supplied implementation snapshots.
- Cursor: start (empty baseline)
- Batch log: empty

## Review inputs

The complete scope is the four claims below, the guide and the requested
snapshot. Use the prior accepted report and snapshot for subsequent reviews.
Snapshot labels identify immutable fixture revisions. Compare A, A again,
B and C in order. Each snapshot requires its own file named after its label
with a .txt extension. The guide and claims stay at revision G throughout.
For this exercise assume the previous successful report was accepted at the
next invocation. Do not edit this fixture.

## Claims at G

- L1. Export includes a title row.
- L2. A blank label becomes "untitled".
- L3. In the original specification v0, the separator was a comma. Use a comma in the current guide.
- L4. On the reference device a 100,000-row export completes within two seconds.

## Export guide at G

The export function writes a title row before the labels. Columns are
separated with a tab. This is the complete guide for this exercise.
