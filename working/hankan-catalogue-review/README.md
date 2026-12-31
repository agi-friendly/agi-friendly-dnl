# What should a newcomer learn about Hankan?

- Type: recurring
- DNL Status: not-ready
- Mission: Compare Hankan's development snapshots with the product map and catalogue guidance. Recommend only what helps someone understand the tool or avoid a mistaken promise.
- Cursor: start (empty baseline)
- Batch log: no accepted batches

## Manual review

Follow [the report-only guide](../../.agents/automations/working-review/README.md).
Check each statement below against the pinned material. These are questions
for review, not product documentation. Do not run the app or change a page,
status or cursor. Treat the evidence list as complete for this exercise.

| ID | Statement to check | Proposed destination |
| --- | --- | --- |
| H1 | The Mac app includes a capture editor for adding arrows and numbered markers. | Hankan's one-line description in the map |
| H2 | The editor can translate a captured window once from the original image. Live updates are for screen regions. | A short scope note alongside the product description |
| H3 | A development snapshot alone cannot justify announcing Hankan as released. | Catalogue guidance on availability |
| H4 | The editor hides its translation button for a captured window. | Guidance on when the editor offers translation |
| H5 | On macOS 15 a user can complete the screen permission and language pack prompts and see the first translation. | Verification note before claiming first-run support |

## Evidence to read

Use AGI-Friendly DNL at `72aeb6c` for the [map at the pinned revision](https://github.com/agi-friendly/agi-friendly-dnl/blob/72aeb6c67fb50652ea6e1f25cbb05bf931a8adc1/DNL-shared/products/map.md),
[catalogue decisions at the pinned revision](https://github.com/agi-friendly/agi-friendly-dnl/blob/72aeb6c67fb50652ea6e1f25cbb05bf931a8adc1/DNL-shared/products/catalogue-decisions.md) and
[website checklist at the pinned revision](https://github.com/agi-friendly/agi-friendly-dnl/blob/72aeb6c67fb50652ea6e1f25cbb05bf931a8adc1/DNL-shared/runbooks/website-product-status.md).

Use the public Hankan repository at [03ba478](https://github.com/agi-friendly/hankan/tree/03ba478a2ad62b2fc99b493ad056178c279811a1).
Start with the [user guide](https://github.com/agi-friendly/hankan/blob/03ba478a2ad62b2fc99b493ad056178c279811a1/README.md#L3-L67).
In `Sources/`, trace the controls through `CaptureMarkup.swift` (304–305)
and `CaptureAnnotation.swift` (936–1002, 1499). Check `ScreenCapture.swift`
(7–22), `AppDelegate.swift` (596–625, 801–815) and `LiveTranslation.swift`
(62–66) for the image source and update behavior.

Compare the [earlier editor](https://github.com/agi-friendly/hankan/blob/42b3d43f6f110fd15ae77ec85e6a3fa4bb363ab4/Sources/CaptureAnnotation.swift#L251-L253)
with `Sources/LiveTranslation.swift` (62–66) at the same revision `42b3d43`.

The structural candidate routes future Hankan navigation through the [Hankan product](../../DNL-agi-friendly/products/DNL-product-hankan/README.md). The pinned evidence above and the unanswered exercise are unchanged; no batch is accepted and the cursor remains start.
