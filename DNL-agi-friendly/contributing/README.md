---
name: "Contributing to AGI-Friendly"
status: "draft"
tags: ["portal-dnl", "guide-dnl", "agi-friendly"]
paths:
  "@organization.md": "{@DNL-agi-friendly}/README.md"
  "@products.md": "{@DNL-agi-friendly}/products/README.md"
  "@ownership.md": "{@DNL-agi-friendly}/contributing/knowledge-ownership.md"
  "@public-boundaries.md": "{@DNL-system}/boundaries/forbidden-actions.md"
  "@evidence.md": "{@DNL-system}/ai/source-evidence.md"
  "@bindings.md": "{@DNL-system}/ai/local-context/paths-json.md"
  "@workflow.md": "{@DNL-system}/workflow/README.md"
---

# Contributing to AGI-Friendly

## Before changing a product

1. Enter through `@products.md`. Read the product decision and the owning
   project route. If that DNL is inaccessible, keep analysis read-only
   and ask for the missing route before editing. This is a contribution
   rule for this workspace. The products run independently of DNL.
2. Use `@bindings.md` to confirm the intended checkout. Check the branch,
   HEAD and existing edits. Follow its own contributor instructions,
   including required reading. A DNL summary cannot waive those instructions.
3. Explain the user goal, reason for the rule, exception at risk and
   smallest useful check. Work within the authorized scope. Use
   `@evidence.md` to report what was inspected, run and left open.

## Leave a route for the next contributor

Use `@ownership.md` to choose where the knowledge belongs. Record ongoing
investigation, design alternatives and handoffs under `@workflow.md`.
Keep the product guide usable without access to those notes.

Apply `@public-boundaries.md` before recording anything on any public
branch. Preserve shareable intent even for unreleased products. Omit raw
chats, private code, personal paths and restricted links. Publication
and release require explicit authorization. Return to `@organization.md`.
