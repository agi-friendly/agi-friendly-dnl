---
name: "Where AGI-Friendly knowledge belongs"
status: "draft"
tags: ["guide-dnl", "agi-friendly", "architecture"]
paths:
  "@contributing.md": "{@DNL-agi-friendly}/contributing/README.md"
  "@products.md": "{@DNL-agi-friendly}/products/README.md"
  "@system.md": "{@DNL-system}/README.md"
  "@workflow.md": "{@DNL-system}/workflow/README.md"
  "@config": "{@dnl-root}/dnl-config.toml"
  "@example-product": "{@DNL-product-super-git}/README.md"
  "@example-project": "{@DNL-super-git}/README.md"
---

# Where AGI-Friendly knowledge belongs

A contributor should be able to plan a task from DNL, including the
reason a tempting shortcut would be wrong. Each answer has one owner.
Link to that answer from the other places where the question arises.

| Question | Owner |
| --- | --- |
| How do we write, navigate, review and archive DNL? | Shared rules in `@system.md`. Keep workspace policy here in the organization layer. |
| What do all our products share? | Organization philosophy, contribution rules and operations. |
| What does a feature mean, why did we choose it and which exceptions matter? | Product domains and UX decisions, shared across implementations. |
| Which screen, module, code path and check implement that behavior? | Project DNL for one source repository, including platform and role limits. |
| Which command works now? What does the code actually do? | Source repository, including current usage, build and test guides, executable contracts and tests. |
| What did we try? What is pending? | A working bundle under `@workflow.md` for investigations, alternatives, design sketches and handoffs. Review reusable claims individually. |

## Add a product or project

- Register the product in `@products.md`. Give its entry a purpose and
  routes to domains, UX decisions and confirmed projects. A concept can
  have no project yet. A product with several projects owns their shared
  vocabulary once.
- In `@config`, map `DNL-product-<slug>` to the product and
  `DNL-<repo>` to its project under `projects/`. The external `<repo>`
  token identifies the actual source. Keep local bindings private.
  Check scan, link and portal coverage for new entries.
- Use `@example-product` and `@example-project` to see the distinction.
  A project entry gives scope, revision, instructions and next steps.
  Route to screen or module maps, coding rules, Git conventions and
  build/test procedures when evidence exists. Inline a short route.
  Split an independent task into a leaf when its details obscure other
  tasks. Skip empty directories and invented conventions.

## Check the route after a change

Start from `@contributing.md` with the original user question. If the
answer requires reading a chronology, move the current answer to its
owner and keep history available on demand. When two pages disagree,
check intent and source separately. Record unresolved differences.
Repair inbound links and verify one representative task as well as QA.
