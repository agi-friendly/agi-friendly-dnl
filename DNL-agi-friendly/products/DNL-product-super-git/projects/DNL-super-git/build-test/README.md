---
name: "Super Git build and verification routes"
status: "draft"
tags: ["portal-dnl", "guide-dnl", "super-git", "verification"]
paths:
  "@project.md": "{@DNL-super-git}/README.md"
  "@source": "{@super-git}"
  "@tauri": "{@super-git}/desktop/tauri"
  "@checks": "{@super-git}/desktop/tauri/tests"
---

# Super Git build and verification routes

Start at `@project.md` and check `@source/AGENTS.md` in the selected checkout.
These routes describe source at `3753b45`. No build or test was run for this map.

## Choose the workspace

- **Core and CLI**. From `@source`, run `cargo fmt --all --check`,
  `cargo clippy --all-targets -- -D warnings`, `bash scripts/ci/test.sh`
  and `git diff --check`. The wrapper runs `cargo test` with an isolated
  home. Keep its temporary root outside all checkouts.
- **Tauri**. This is a separate Cargo workspace. Follow Build and Verify in
  `@tauri/README.md` for the host. Run the locked npm install and `npm test`
  in `@tauri/web`. Build the matching package from `@tauri` and run its
  format, release Clippy and `cargo test --release --locked` checks.
  Use a private external `SUPER_GIT_DOGFOOD_ROOT` for generated profiles
  and fixtures. Keep reports outside the checkout.
- **AppKit**. Use Verify in `@source/docs/desktop.md` for the separate
  macOS trial and its profiles. Consult `@source/docs/desktop-parity.md`
  for scenarios that need fresh evidence on each platform.

## Choose the Tauri role

| Question | Build and evidence |
| --- | --- |
| Can the ordinary Organizer inspect changes? | Use the standard package. On macOS, check the pinned target with `Organizer.command --check-changes` and `@checks/verify_workspace_changes.py`. Ordinary Windows working status is unavailable here. Neither standard build offers Git writes or network controls. |
| Does the log match Git? | Standard Practice uses generated repositories. Pass the hidden Practice check report to `@checks/verify_ui.py` as documented for the host. Manager Practice exercises the Organizer with a separate example catalog. |
| Can a user stage or commit in Writer Lab? | Build both the standard and separate macOS `--workspace-write-lab` packages per `@tauri/WRITER-LAB.md`. Only the lab's generated pair is eligible. Check `@checks/verify_writer_launch.py` and the feature-specific Cargo tests. |
| Can Work History replay a failed attempt? | Use the same macOS Writer Lab setup and `@checks/verify_work_history.py`. Inspect `recorded_evidence_cannot_resolve_or_replay_an_attempt` in `@tauri/src/writer/tests/history.rs` and the display checks in `@tauri/web/tests/work_history.cjs`. Selecting a record only inspects its evidence. |
| What happens to draft pins when the same text is saved again? | Compare editing with discarding and recreating the draft in `@tauri/src/bookmarks/tests/draft_pins.rs`. See `@tauri/web/tests/draft_pins.cjs` for the UI and `@checks/verify_organizer.py` for the packaged check. |
| Does Stage Practice allow commits? | No. `@tauri/StagePractice.command` uses the Writer Lab package with its own profiles. It can stage two eligible Atlas modifications. Check cancellation and `@checks/verify_stage_consent.py`. |
| Does Work Changes Practice imply ordinary Windows support? | No. `@tauri/WORK-CHANGES.md` covers a separately built reader with two fixed examples. Use `@checks/verify_integration_roles.py` after building the standard and Work Changes packages plus Branch Manager on macOS. |

## Reproduce a draft pin report

Use a disposable profile in Manager Practice. Save a nonblank draft,
attach two different loaded commits, then repeat the first pin. Check
that the same draft has two references and the first deadline did not
move. Edit the message and check again. Discard and recreate it only
on the fixture. Verify the old pins become unavailable and removable.
Trace the deadline and duplicate handling in `publish_pin` in
`@tauri/src/bookmarks/pins.rs`. Compare the cases in the table above.

## Report the result

Record revision, OS, package, launcher, fixture, checks run and skipped cases.
Hidden writer checks cancel prompts. A native test binary can exercise real
Git transactions on fixtures. Compare the intended result and unchanged
files, index entries and unrelated checkouts. Physical consent, picker,
accessibility and IME behavior need separate observations.
