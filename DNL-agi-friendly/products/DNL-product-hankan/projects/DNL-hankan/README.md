---
name: "Hankan source project"
status: "draft"
tags: ["portal-dnl", "hankan", "source"]
paths:
  "@product.md": "{@DNL-product-hankan}/README.md"
  "@contributing.md": "{@DNL-agi-friendly}/contributing/README.md"
  "@source": "{@hankan}"
  "@screen-map.md": "{@DNL-hankan}/screen/navigation.md"
  "@build-test.md": "{@DNL-hankan}/build-test/README.md"
---

# Hankan source project

- Expected capture and translation behavior starts at `@product.md`.
- Missing a URL or original text after a translation failure? Follow
  `@screen-map.md` from recognition to **Copy source**.
- Use `@build-test.md` for the mixed-language fixture, automated checks
  and manual verification.

Source evidence at `03ba478a2ad62b2fc99b493ad056178c279811a1` covers the
macOS area translation flow, relevant tests and build guides. No app,
test, permission prompt or language pack dialog was run for this map.
Before editing, follow `@contributing.md`, verify the selected `@source`
checkout and revision, then read `@source/README.md`.
