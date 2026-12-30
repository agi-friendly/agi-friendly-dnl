---
name: "Super Git implementation rules"
status: "draft"
tags: ["portal-dnl", "rule-dnl", "super-git"]
paths:
  "@project.md": "{@DNL-super-git}/README.md"
  "@navigation.md": "{@DNL-super-git}/screen/navigation.md"
  "@build-test.md": "{@DNL-super-git}/build-test/README.md"
  "@source": "{@super-git}"
  "@tauri": "{@super-git}/desktop/tauri"
---

# Super Git implementation rules

At `3753b45`, `@source/AGENTS.md` sets the reading order and contributor
rules. Follow the selected checkout's instructions before editing. Use
`@source/docs/safety-model.md` for the safety contract and
`@source/docs/architecture.md` for ownership.

## Trace a change

- **CLI**. Start with `@source/docs/command-reference.md` and
  `@source/crates/super-git-cli/src/main.rs`. Keep success and failure
  output JSON by default. Human output requires `--human`. Inspection
  is read-only. Never execute a suggested command string.
- **Core**. Follow the action into `@source/crates/super-git-core/src/git`.
  Keep preview, fresh validation and execution separate. Construct
  commands from allowed operations and structured inputs. Offer undo
  only where local provenance and the action contract support it.
- **Tauri**. Find the screen in `@navigation.md`. Check build features in
  `@tauri/Cargo.toml` and native role checks in `@tauri/src/main.rs`.
  Keep checkout grants and approvals native. Treat the viewed log and
  the pinned Work Target independently. See `@tauri/src/session.rs` for
  window-local selection, cancellation and stale requests.

Follow the surrounding style and prefer structured Git output. Reproduce
risky transitions on disposable repositories. For example, switch tabs
during a pending read and check that its delayed reply cannot replace
the new selection or move a pin. Use `@build-test.md` for matching checks
and `@project.md` for other routes.
