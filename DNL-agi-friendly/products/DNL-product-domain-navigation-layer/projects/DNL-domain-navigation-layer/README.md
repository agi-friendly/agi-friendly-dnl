---
name: "Domain Navigation Layer source project"
status: "draft"
tags: ["portal-dnl", "dnl", "source"]
paths:
  "@product.md": "{@DNL-product-domain-navigation-layer}/README.md"
  "@system.md": "{@DNL-system}/README.md"
  "@contributing.md": "{@DNL-agi-friendly}/contributing/README.md"
  "@source-repo": "{@domain-navigation-layer}"
---

# Domain Navigation Layer source project

Use `@contributing.md` and the selected `@source-repo/AGENTS.md` for
changes to the public starter. This workspace integrated the local
starter branch at `55534027cedbfa90bdd49c2e95e7edee7c461aff`, based on
`55056a2cf992e5d536519cbfc6dcd647e4d6234a`. Check the selected revision
before editing. Integration here makes no claim about publication.

| Question | Starter source route |
| --- | --- |
| Why keep an empty column? | `@source-repo/DNL-example/decisions/csv-column.md` illustrates the decision and check. |
| Why did the agent open the wrong layer? | Replay the question against `@source-repo/DNL-system/ai/doc-selection-rules.md`, then check local entry overrides. |
| What does a source token select? | Follow `@source-repo/dnl-config.toml` and `@source-repo/scripts/dnl/paths.md` to `@source-repo/scripts/dnl/repository_identity.py` and `@source-repo/tests/dnl/test_local_paths.py`. |
| How do I verify a starter change? | From the source root, run `python3 -m unittest discover -s tests/dnl`. Follow `@source-repo/docs/upstream-updates.md` for index, QA and integration checks. Recheck a real route in the consuming workspace. |

For rules installed in this workspace use `@system.md`. For the product
purpose return to `@product.md`.
