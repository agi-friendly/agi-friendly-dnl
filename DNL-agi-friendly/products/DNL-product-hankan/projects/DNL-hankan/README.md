---
name: "Hankan source project"
status: "draft"
tags: ["portal-dnl", "hankan", "source"]
paths:
  "@product.md": "{@DNL-product-hankan}/README.md"
  "@source-repo": "{@hankan}"
  "@screen-map.md": "{@DNL-hankan}/screen/navigation.md"
  "@build-test.md": "{@DNL-hankan}/build-test/README.md"
---

# Hankan source project

Confirmed public repository: [hankan][source]. Source token `@source-repo`
identifies the explicitly chosen working directory. The public README and
tree at revision 03ba478 are the source anchor for these routes, not a
new app or native acceptance test.

- User-facing concepts: `@product.md`.
- Capture, translation and settings → code routes: `@screen-map.md`.
- Build and verification entry points: `@build-test.md`.

Read the source repository's actual documents before altering behavior.
Do not infer a release or GUI state from these routes.

[source]: https://github.com/agi-friendly/hankan/tree/03ba478a2ad62b2fc99b493ad056178c279811a1
