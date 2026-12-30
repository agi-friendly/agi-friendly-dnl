---
name: "Super Git log selection and comparison"
status: "draft"
tags: ["decision", "super-git", "ux", "history"]
paths:
  "@product.md": "{@DNL-product-super-git}/README.md"
  "@model.md": "{@DNL-product-super-git}/domains/product-model.md"
  "@screen.md": "{@DNL-super-git}/screen/navigation.md"
---

# Super Git log selection and comparison

**What does a second selection add?** It depends on the object. A person
comparing two branches wants to see each shared commit once. A person
investigating two checkouts needs to see which checkout supplied each row.

## Branches within one repository

The sidebar review on 2026-12-29 chose a click interaction. A plain click
selects one branch. Command-click on macOS or Ctrl-click on Windows toggles
membership. A double-click follows one ref. Selecting a branch leaves the
checkout and pinned Work Target alone. If the tip is outside the current
view, say so and offer to navigate.

The proposed **show selected histories** action would show the union of
commits reachable from the selected tips. It would let people choose refs
without typing their names. A symmetric difference (`A...B`) answers a
different question. Keep it separate.

**Acceptance example.** Branches A and B share root R and each adds one
commit, A1 or B1. The proposed union contains R, A1 and B1 once each.
A symmetric difference omits R. If both labels point to A1, the union
contains A1 and R once each. The two labels remain distinct choices.

This is design intent. At [3753b45][picker] the reference picker opens one
exact ref. The separate Combined HEADs view in `@model.md` reads two local
checkouts. Even if both show A1, each checkout contributes its own row.

## Commits within a log

The changed-files review on 2026-12-28 separated quick browsing from a
comparison someone wants to keep open. The bottom list should follow
selection without an extra keystroke. The separate viewer should keep its
opening snapshot while the user browses other commits in the same scope.
If an older request finishes late, it must not replace the newer selection
or steal focus from a search field.

**Acceptance example.** Select an edit and its immediate revert. The file
belongs in the list of touched paths even when the verified net comparison
is empty. Pin that snapshot, select only the revert below and check that
the two views diverge. A count of change records is never a line count.
A missing comparison is different from a verified empty one.

Use `@screen.md` and the [desktop guide][guide] for the source, role limits
and checks. These examples specify what to look for. No application was
run for this note. Return to `@product.md` for the product routes.

[picker]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/desktop/tauri/web/src/ref_picker.ts#L337-L345
[guide]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/desktop/tauri/README.md
