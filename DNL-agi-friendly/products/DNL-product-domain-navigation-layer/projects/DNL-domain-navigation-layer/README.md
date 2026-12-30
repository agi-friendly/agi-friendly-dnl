---
name: "Domain Navigation Layer source project"
status: "draft"
tags: ["portal-dnl", "dnl", "source"]
paths:
  "@product.md": "{@DNL-product-domain-navigation-layer}/README.md"
  "@system.md": "{@DNL-system}/README.md"
  "@source-repo": "{@domain-navigation-layer}"
---

# Domain Navigation Layer source project

Confirmed public repository: [domain-navigation-layer][source]. At
[revision 55056a2][source], the starter includes a system portal
(DNL-system/README.md), fictional example (DNL-example/README.md),
reader-facing docs, a configurable scan and path schema
(dnl-config.toml), and portable tooling (scripts/dnl/README.md).

Use the explicit local source binding `@source-repo` for code inspection.
The source tooling owns its implementation and tests (scripts/dnl,
tests/dnl). The local workspace's shared DNL rules are reached through
`@system.md`. They remain distinct from workspace-specific knowledge.

For product intent return to `@product.md`. The source anchor is a
navigation reference, not a claim of new runtime tests or release status.

[source]: https://github.com/agi-friendly/domain-navigation-layer/tree/55056a2cf992e5d536519cbfc6dcd647e4d6234a
