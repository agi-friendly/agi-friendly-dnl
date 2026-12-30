---
name: "DNL navigation model"
status: "draft"
tags: ["guide-dnl", "dnl", "architecture"]
paths:
  "@product.md": "{@DNL-product-domain-navigation-layer}/README.md"
  "@project.md": "{@DNL-domain-navigation-layer}/README.md"
  "@system.md": "{@DNL-system}/README.md"
---

# DNL navigation model

An exporter writes an empty column. The source shows how it does so.
The missing context is that a downstream importer reads the next value
by position. A contributor who knows that reason can plan a change,
identify the affected consumer and specify a regression check before
touching code. See the fictional CSV decision via `@project.md`.

DNL connects the decision and its exceptions to the component, source
and check. Keep working notes available for review. Preserve reusable
knowledge at its owner so future work does not depend on reading old
conversations. A documented plan still needs verification at the
selected revision.

Use `@system.md` for this workspace's operating rules and `@project.md`
for the starter implementation. Return to `@product.md`.
