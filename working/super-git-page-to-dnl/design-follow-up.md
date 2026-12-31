# Super Git design questions still worth testing

[Working intake](README.md) · 2026-12-31 · **not-ready**

These are selected open questions from the December 25–29 design reviews.
The [desktop guide at 3753b45][guide] supplies the comparison point.
The checks below are proposed. No runtime result or change of product
scope follows from this review.

## SG-D01 · What expires when I pin a cause?

The December 27 Work review wanted a quick way to mark a cause without
remembering exceptions for each feature. A reference may outlive a
debugging session. Saving it again should never be necessary just to
keep working through the weekend.

- **Decision to preserve.** Calculate expiry from the original save. Keep
  a change to one bookmark separate from setting a default for future ones.
- **Test.** Save A and B with 24 hours. Change B to seven days and save C.
  A stays at 24 hours. C gets seven days only if the user also changed the
  default. Repeat with a draft pin and check that the existing fixed
  24-hour pin is independent of the bookmark setting.
- **Open.** A custom pin duration, a marked file or line before a message
  exists, and a note on a reference are design candidates. The inspected
  pin requires a saved nonblank draft and references a loaded commit.
  Decide who owns a reference before a draft exists and what happens
  when that draft is discarded.

See the [retention policy](../../DNL-agi-friendly/products/DNL-product-super-git/domains/product-model.md)
and [historical studies](../../DNL-agi-friendly/products/DNL-product-super-git/projects/DNL-super-git/screen/prototypes/README.md).

## SG-D02 · What should a copied selection tell the next reader?

The December 27 Work review wanted to share the files a person selected
without losing the difference between a changed file and a reference
used to explain it.

- **Current source.** A standard Work log has a separate context review.
  For a single commit, Tree or List can include selected changed paths.
  Repository display name and subject are optional. The selection does
  not add file contents, a diff or a transmission to an agent.
- **Test.** Select two paths. Compare opening the context menu on a
  checked path with opening it on an unchecked one. Verify the exact
  selection in the preview. Cancel, reopen and check that optional
  fields start unchecked. Keep ordinary row copy independent.
- **Open.** A draft export with separate changed files and references,
  revision, line range and notes still needs a design. Consider how to
  identify the source when the receiving person has different local
  checkout names.

## SG-D03 · Which choices survive a switch?

The December 26–27 Manager review chose an unnamed start. People can
decide to save a group after discovering which folders they need.
The December 25 screen sketches also proposed restoring unsaved text.
At the inspected revision, **Save Draft** matters. Do not promise
recovery of an unsaved edit after the process exits.

- **Test.** Make two spaces sharing one checkout in different positions.
  Save a draft, switch to a space without its target, then return. Compare
  saved membership, temporary tab order, Viewing and Work Target
  individually. Reopen the profile and check the saved text with an
  unchanged branch and HEAD. Never restore execution approval.
- **Open.** Sharing edit state across windows, collision handling, and
  one action spanning multiple repositories remain separate decisions.
  Use a disposable fixture for any future tests of interrupted work.

For the December 28–29 distinction between multiple branches, multiple
checkouts and multiple selected commits, see the [selection examples](../../DNL-agi-friendly/products/DNL-product-super-git/ux/log-selection.md).
For the implementation and test routes, start at the [project entry](../../DNL-agi-friendly/products/DNL-product-super-git/projects/DNL-super-git/README.md).

[guide]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/desktop/tauri/README.md
