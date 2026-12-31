---
name: "Super Git historical product decisions"
status: "draft"
tags: ["decision", "agi-friendly", "super-git"]
paths:
  "@product-map.md": "{@DNL-agi-friendly}/products/README.md"
  "@product-model.md": "{@DNL-product-super-git}/domains/product-model.md"
  "@navigation.md": "{@DNL-super-git}/screen/navigation.md"
---

# Super Git historical product decisions

For the product catalogue, see `@product-map.md`.

- `@product-model.md` explains purpose, product vocabulary and durable decisions.
- `@navigation.md` routes a new agent to the current source and screen surfaces
  at the fixed main baseline, including ordinary vs Practice boundaries.

The two documents are draft editorial knowledge anchored to public source
revision 3753b45 (2026-12-30 intake), not a release claim. Tauri is the chosen
desktop direction for macOS and Windows; AppKit remains an older separate
trial. The historical notes below preserve the initial CLI decision and
desktop goals from 2026-12-25.

## Why the project started with a CLI

The [early notes][notes] explored linked worktrees, saved repositories
and independent log windows. [ADR 0001][adr] chose a CLI first so the
team could test Git operations without a desktop UI.

At the historical [revision 13045eb][core], the Rust core and CLI defined
the implementation snapshot. Its [roadmap][roadmap] put the desktop
prototype at stage 11; this is not current readiness. Preserve JSON defaults,
the inspect, preview and execute checks for writes, and the [limits on undo][safety]. Keep implementation
contracts and tests in the source repository.

## Historical desktop goals (2026-12-25)

Make the desktop useful for people who switch between worktrees every
day. They need to open a log from a folder, return to the same workspace
and read earlier changes while composing a commit. Validate these tasks
before spending time on visual polish. Basic Git workflows must work
without an AI account. Revisit agent integrations when a shared workflow
saves effort.

A Repo Space groups repositories and their working trees by task.
Start with one log. Let people inspect other histories without changing
the working tree they will commit to. Test a read-only desktop flow first.
A follow-up decision in the source repository should explain the change
in priority and which CLI guarantees remain in force.

## Historical related-commit design (not an ordinary execution capability)

The design proposed that a person who commits one task across several repositories should be able
to find the other commits later from any one of them. Each repository
still gets its own commit and result. Show partial success and offer to
retry only unfinished work after checking its current state.

One design to evaluate is a local record of successful commits from
the same operation, keyed by repository and full commit ID. Avoid
changing commit messages. If a rewrite breaks a link, show the
uncertainty. A similar subject or timestamp alone cannot establish it.
Cross-device sync and automatic remapping remain open questions. This
paragraph preserves the historical motivation; see `@product-model.md`
for the implemented explicit Linked Work and Combined reading scope.

[notes]: https://github.com/agi-friendly/super-git/tree/13045ebc41c9a390a09847cb832ac33acf97998e/docs/archive/original-notes
[adr]: https://github.com/agi-friendly/super-git/blob/13045ebc41c9a390a09847cb832ac33acf97998e/docs/adr/0001-cli-first.md
[core]: https://github.com/agi-friendly/super-git/tree/13045ebc41c9a390a09847cb832ac33acf97998e
[roadmap]: https://github.com/agi-friendly/super-git/blob/13045ebc41c9a390a09847cb832ac33acf97998e/docs/roadmap.md
[safety]: https://github.com/agi-friendly/super-git/blob/13045ebc41c9a390a09847cb832ac33acf97998e/docs/safety-model.md
