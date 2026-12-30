---
name: "Where AGI-Friendly knowledge belongs"
status: "draft"
tags: ["guide-dnl", "agi-friendly", "architecture"]
paths:
  "@contributing.md": "{@DNL-agi-friendly}/contributing/README.md"
  "@products.md": "{@DNL-agi-friendly}/products/README.md"
  "@system.md": "{@DNL-system}/README.md"
  "@workflow.md": "{@DNL-system}/workflow/README.md"
  "@checks.md": "{@dnl-root}/tests/workspace/README.md"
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

## Where to put the next answer

Use these names when a topic needs its own route. For a small product,
the portal can hold a short answer until the topic grows. Existing routes
stay in place until their links and readers can move with them.

| Layer | Topic | What belongs there |
| --- | --- | --- |
| Product | `domains/` | Vocabulary, relationships, rules and exceptions across implementations. |
| Product | `decisions/` | A dated choice, the problem it solved, rejected options and when to reconsider. |
| Product | `ux/` | Interaction intent, default behavior and examples that distinguish similar actions. |
| Project | `architecture/` | Component ownership and the path a request follows through this implementation. |
| Project | `screen/` | A visible control, the owning source and role or platform restrictions. |
| Project | `coding-rule/` | Local invariants, exceptions and the source guide that enforces them. |
| Project | `git-info/` | How contributors prepare changes for review in this repository. |
| Project | `build-test/` | Which environment, fixture and checks answer a question. Link to maintained commands. |
| Project | `troubleshooting/` | A recurring symptom, how to distinguish causes and how to confirm recovery. |

For example, a request to change how long a draft pin lasts starts with
the product rule and its rationale. The project identifies the affected
screen, storage and checks. A trial duration and unresolved edge cases
belong in working notes. Keep the product rule in one place.

## Check the route after a change

Start from the root agent entry with the original user question. For
a contribution, follow `@contributing.md` before editing. If the
answer requires reading a chronology, move the current answer to its
owner and keep history available on demand. When two pages disagree,
check intent and source separately. Record unresolved differences.
Repair inbound links. Use `@checks.md` for the workspace tests and a
fresh-reader question in addition to the portable QA checks.
