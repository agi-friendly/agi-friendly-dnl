---
name: "Super Git desktop navigation and capability boundaries"
status: "draft"
tags: ["map-dnl", "guide-dnl", "super-git"]
paths:
  "@project.md": "{@DNL-super-git}/README.md"
  "@product-model.md": "{@DNL-product-super-git}/domains/product-model.md"
  "@checks.md": "{@DNL-super-git}/build-test/README.md"
  "@source": "{@super-git}"
  "@tauri": "{@super-git}/desktop/tauri"
  "@web": "{@super-git}/desktop/tauri/web/src"
  "@native": "{@super-git}/desktop/tauri/src"
---

# Super Git desktop navigation and capability boundaries

See `@project.md` for the inspected revision and `@product-model.md` for
the user-facing terms. Identify the checkout, viewed scope, Work Target,
platform and app role. Confirm the feature and launcher in `@tauri/README.md`
and `@native/main.rs`. Use `@checks.md` for the corresponding test.

## Screen to implementation

| User question | Interface | Native code |
| --- | --- | --- |
| How does the Work log track history, graph and text input? | `@web/app.ts`, `@web/history.ts`, `@web/graph.ts`, `@web/ime.ts` | `@native/reader.rs`, `@native/navigation.rs`, `@native/session.rs` |
| Where does Find Action open Branches & Tags? | `@web/action_palette.ts`, `@web/ref_picker.ts` | `@native/reader.rs`, `@native/navigation.rs` |
| How does Manager register a checkout and save spaces? | `@web/manager.ts`, `@web/tracking.ts` | `@native/organizer.rs`, `@native/discovery.rs`, `@native/organizer/proposal.rs`, `@native/workspace/store.rs` |
| How does macOS open a main without admitting siblings? | `@web/main_only.ts`, `@web/primary_logs.ts` | `@native/organizer/main_only.rs`, `@native/organizer/main_only/picker.rs`, `@native/worker/main_only.rs` |
| Which registered worktree HEADs can I see? | `@web/worktree_heads.ts`, `@web/manager.ts` | `Check::catalog` in `@native/organizer.rs`. The separate `@native/organizer/heads.rs` contains tests. |
| Where is the macOS Open Tabs overview? | `@web/overview.ts` | `@native/research.rs`, `@native/overview.rs` |
| Which checkout owns the saved draft? | `@web/manager.ts`, `@web/draft.ts` | `@native/workspace/model.rs`, `@native/workspace/drafts.rs` |
| How does macOS inspect pinned Changes with Apple Git? | `@web/changes.ts`, `@web/preview.ts` | `inspect_changes` in `@native/inspection.rs`, `@native/changes.rs`, `@native/changes/candidate.rs` |
| What follows the selected commit and what stays open? | `@web/single_follow.ts`, `@web/selected_files.ts`, `@web/log_preview.ts`, `@web/quicklook.ts`, `@web/patch_counts.ts` | `@native/revision/single.rs`, `@native/session/single.rs`, `@native/session/selected.rs` |
| How do I inspect a file, diff or last edit? | `@web/revision.ts`, `@web/file_lines.ts`, `@web/patch_reader.ts`, `@web/split_view.ts`, `@web/blame.ts`, `@web/selection_history.ts` | `inspect_revision` in `@native/inspection.rs`, `@native/revision.rs`, `@native/revision/blame.rs`, `@native/revision/viewer.rs` |
| What goes into Copy Context? | `@web/copy_context.ts`, `@web/columns.ts`, `@web/file_choices.ts` | `@native/session/selected.rs` supplies selected file data. |
| What keeps bookmarks, draft pins and links distinct? | `@web/bookmarks.ts`, `@web/draft_pins.ts`, `@web/links.ts` | `@native/research.rs`, `@native/bookmarks.rs`, `@native/bookmarks/pins.rs`, `@native/links.rs` |
| How do two checkouts contribute to Combined HEADs? | `@web/combined.ts` | `@native/research.rs`, `@native/combined.rs` |

### Separate roles

| Question | Interface | Native code |
| --- | --- | --- |
| How does Branch Manager Practice compare branches on macOS? | `@web/branches.ts`, `@web/branch_table.ts` | `@native/session/branches.rs` |
| Where does macOS Manager Practice preview and save one patch? | `@web/patch.ts` | `@native/session/patch.rs`, `@native/patch_export.rs` |
| How does Writer Lab read Work History? | `@web/work_history.ts` | `@native/writer/history.rs`, `@native/writer/history/evidence.rs` |

Follow a native route into `@source/crates/super-git-core/src/git` or
`@source/crates/super-git-core/src/config` when necessary. For earlier AppKit
scenarios see `@source/docs/desktop.md` and `@source/docs/desktop-parity.md`.

## Which role can use the feature?

These are source-level observations at the fixed baseline. The role,
selection, checkout and evidence guards in the product remain authoritative.

| Scope | Source-documented capability |
| --- | --- |
| Standard, eligible ordinary read/profile operations | Local history, ref browsing, paged search, changed paths and comparisons, committed file investigation, local context/refs, Manager catalog, saved spaces and draft metadata in the supported surfaces. Secondary, Combined and standalone views have narrower capabilities. |
| Standard macOS only | Explicit main-only read, offline Fetch review, Overview, ordinary pinned-checkout Changes inspection and limited read-only staged or working-content reviews. Source scope does not include executing Stage or Commit. |
| Separate generated Practice or research | Branch/Worktree and Branch Manager Practice; Partial Family Practice; Changes/Work Changes Practice; selected-line Trace Practice; Fetch and Writer/Stage Practice. Saving one committed patch is limited to macOS Manager Practice. Writer Lab Work History reads recorded attempts and verifies their available evidence in its primary window; it is not an ordinary operation or a replay control. These surfaces use distinct fixture and role constraints. |
| Unavailable in ordinary desktop | Git write and network controls; real-account authentication; general partial-family admission; working inspection in ordinary Windows. Windows does not gain macOS Main Only. Do not infer parity from source presence or prior AppKit demonstrations. |

In the standard primary log, the lower changed-file list follows a
selected commit; the viewer opened with the Space key holds its own snapshot.
This viewer pin is independent of Work Target and Pin to Draft.
Only the single-commit Table requests line counts. Multiple selected
commits can show the union of touched paths even across gaps. Accumulated
Diff additionally requires a verified consecutive chain without merges. First-parent/root and unavailable
comparisons are different from a verified empty diff. Blame/last-edit
attribution is not full selected-line history.

### Mac warning-only family fallback

In the primary standard macOS Organizer, **Open Main Once…** is a
temporary HEAD read without registration. **Read Main Only…** can save a
separate local main-only record. Each requires a new native choice of the
main folder and a separate owner confirmation, default Cancel. It cannot
re-use a failed family selection. The bounded read session expires; a
saved record is not a renewed grant. Linked admin entries remain
unverified warnings; the selected main reader does not open sibling
folders. A lock marker is not a diagnosis or deletion recommendation.

The main-only record is separate from the normal catalog, tabs, spaces,
working status, target and draft. No automatic reopening on restart, no
ordinary family or write grant, no Windows equivalent at this anchor.
Read the scope and bounds in `@tauri/PRIMARY-LOGS.md` and
`@tauri/README.md`. Partial Family Practice is a separate synthetic scope.

### Writer Lab Work History

In the primary Writer Lab window, open **Work History** and select
the attempt. Opening or filtering the current page of up to 50 attempts
does not read Git. Check the recorded outcome and the evidence separately
as described in `@tauri/WRITER-LAB.md`.

| Evidence shown | What the reader can conclude |
| --- | --- |
| Recorded only | The profile records an attempt. A missing result stays Pending. |
| Commit verified | The original commit remains reachable from the same checkout. Compare the full ID, parent, tree and patch with the intended change. |
| Staged index verified | The current index installation and its backup match the recorded operation. |
| Verification unavailable | The record remains, but the live result could not be confirmed. An intervening commit or index change can cause this. |

History cannot retry, write, roll back or recover an attempt. **Check
Record** is a separate flow for a matching unresolved attempt. AppKit,
Fetch and multi-repository runs are outside this journal. See the Work
History row in `@checks.md` for the no-replay test.

### Source guides by question

- Changes and writing roles use `@tauri/WORK-CHANGES.md` and `@tauri/WRITER-LAB.md`.
- Offline review and fixture transfer use `@tauri/FETCH.md`.
- Main-only and partial-family reads use `@tauri/SELECTED-CHECKOUT.md` and `@tauri/PARTIAL-FAMILY-MODEL.md`.
- Attribution and experimental tracing use `@tauri/BLAME-INTEGRATION.md` and `@tauri/RANGE-TRACE-PREWORK.md`.
- Local branch comparison uses `@tauri/MANAGER-BRANCHES.md`.

Check runtime availability, native dialogs, IME, accessibility and
profile migration independently. A hidden fixture run cannot demonstrate
those results.
