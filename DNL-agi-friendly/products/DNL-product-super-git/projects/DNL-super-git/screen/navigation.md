---
name: "Super Git desktop navigation and capability boundaries"
status: "draft"
tags: ["map-dnl", "guide-dnl", "super-git"]
paths:
  "@super-git.md": "{@DNL-product-super-git}/README.md"
  "@product-model.md": "{@DNL-product-super-git}/domains/product-model.md"
---

# Super Git desktop navigation and capability boundaries

Use this map when a task refers to a Super Git UI control, local history or
repository organization. Start with `@super-git.md` and `@product-model.md`
for terminology. The source anchor is [main 3753b45][source], inspected
on 2026-12-30. It is not an assertion about a released binary or test result.

## Start here

1. Confirm the requested product checkout, source revision, platform and
   app role. Read its AGENTS.md and the [Tauri guide][desktop]. The [AppKit
   guide][appkit] and [desktop parity map][parity] preserve earlier
   behavior and reference scenarios; they are not the current capability list.
2. Identify the active checkout, viewed scope and Work Target before using
   a screen. Local profile hints do not replace fresh identity evidence.
3. Select the route below, inspect only the relevant files and native scope
   checks, then follow into the Rust core when the question requires it.
   Test definitions and source presence are not observed execution.
4. Report unknown, stale or unavailable explicitly. No read action may be
   interpreted as permission to stage, commit, contact a remote or repair
   a worktree.

## Screen → implementation

Paths in this table are relative to the fixed **product** source repository,
not the DNL repository. Frontend paths start at `desktop/tauri/web/src/`;
native paths start at `desktop/tauri/src/`. Use the public source tree
to check a path if starting from another revision.

| Surface and intent | Frontend entry points | Native entry points |
| --- | --- | --- |
| Work log: history, graph, selection, refs | app.ts, history.ts, graph.ts, ime.ts, ref_picker.ts | reader.rs, navigation.rs, session.rs |
| Find Action and Branches & Tags | action_palette.ts, ref_picker.ts, branches.ts | session/branches.rs, navigation.rs |
| Repo Manager, registration and saved Spaces | manager.ts, tracking.ts | organizer.rs, discovery.rs, organizer/proposal.rs, workspace/model.rs, workspace/store.rs |
| macOS Main Once / Main Only | main_only.ts, primary_logs.ts | organizer/main_only.rs, organizer/main_only/picker.rs, worker/main_only.rs |
| Overview and registered Worktree HEADs | overview.ts, worktree_heads.ts, branch_table.ts | overview.rs, organizer/heads.rs, session/branches.rs |
| Work Target, draft and local Changes inspection | draft.ts, file_choices.ts, changes.ts, selection_review.ts | workspace/drafts.rs, changes.rs, session/reviews.rs, preview.rs |
| Selected commit paths and following/pinned viewer | single_follow.ts, selected_files.ts, quicklook.ts, statistics.ts | revision.rs, revision/statistics.rs, session/single.rs, session/selected.rs |
| File viewer, diff, blame, last edits | revision.ts, file_lines.ts, patch_reader.ts, split_view.ts, blame.ts, selection_history.ts | revision/single.rs, revision/blame.rs, revision/viewer.rs, session/patch.rs |
| Local references and selected context copy | copy_context.ts, bookmarks.ts, draft_pins.ts, links.ts | bookmarks.rs, bookmarks/pins.rs, links.rs, workspace/drafts.rs |
| Combined HEADs | combined.ts | combined.rs |
| Writer Lab Work History: recorded attempts and evidence | work_history.ts | writer/history.rs, writer/history/evidence.rs |

Use `crates/super-git-core/src/git/` or `crates/super-git-core/src/config/`
only after identifying the native route. The product repository owns
implementation details, not this map.

## Main included does not mean ordinary enabled

These are source-level observations at the fixed baseline. The role,
selection, checkout and evidence guards in the product remain authoritative.

| Scope | Source-documented capability |
| --- | --- |
| Standard, eligible ordinary read/profile operations | Local history, ref browsing, paged search, changed paths and comparisons, committed file investigation, local context/refs, Manager catalog, saved spaces and draft metadata in the supported surfaces. Secondary, Combined and standalone views have narrower capabilities. |
| Standard macOS only | Explicit main-only read, offline Fetch review, Overview, ordinary pinned-checkout Changes inspection and limited read-only staged or working-content reviews. Source scope does not include executing Stage or Commit. |
| Separate generated Practice or research | Branch/Worktree and Branch Manager Practice; Partial Family Practice; Changes/Work Changes Practice; selected-line Trace Practice; Fetch and Writer/Stage Practice. Saving one committed patch is limited to macOS Manager Practice. Writer Lab Work History reads recorded attempts and verifies their available evidence in its primary window; it is not an ordinary operation or a replay control. These surfaces use distinct fixture and role constraints. |
| Unavailable in ordinary desktop | Git write and network controls; real-account authentication; general partial-family admission; working inspection in ordinary Windows. Windows does not gain macOS Main Only. Do not infer parity from source presence or prior AppKit demonstrations. |

In the standard primary log, the lower changed-file list follows a
selected commit; a separate Space viewer pins its current snapshot.
Only the single-commit Table requests line counts. Multiple selected
commits can provide a bounded union and an accumulated comparison only
when the required chain is verified. First-parent/root and unavailable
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
Read the scope and bounds in [Primary Logs][primary] and the [desktop
guide][desktop]. Partial Family Practice is a separate synthetic scope.

### Writer Lab Work History

The [Writer Lab guide][writer], Work History section, documents the primary
Writer Lab window's recorded-attempt browser, including recorded-only,
verified and verification-unavailable outcomes. Its source route is
`work_history.ts` to `writer/history.rs` and
`writer/history/evidence.rs`. Reading or filtering the journal does not
itself read Git; selecting a record can verify bounded evidence. It is not
a retry, write, rollback or automatic recovery action, and it does not
import AppKit, Fetch or multi-repository runs. This describes source at
the fixed revision, not a newly observed runtime result.

### Product-owned detail guides

Read only the applicable document in the fixed [Tauri tree][tauri]:
WORK-CHANGES.md and WRITER-LAB.md (inspection and write-role boundaries);
FETCH.md (offline review vs generated fixture transfer); PRIMARY-LOGS.md,
SELECTED-CHECKOUT.md and PARTIAL-FAMILY-MODEL.md (main/partial scope);
BLAME-INTEGRATION.md and RANGE-TRACE-PREWORK.md (line attribution vs
trace research); MANAGER-BRANCHES.md (local branch comparison).
A hidden test, synthetic fixture or timing measurement cannot establish
physical native dialogs or ordinary product permissions.

No screenshot is claimed as current evidence by this map. Runtime
availability, native picker/IME/accessibility and actual user profile
migration require separate, revision-bound observations.

[source]: https://github.com/agi-friendly/super-git/tree/3753b45f912f2c2c844665be5a64c2f5b3daf2b2
[desktop]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/desktop/tauri/README.md
[appkit]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/docs/desktop.md
[parity]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/docs/desktop-parity.md
[primary]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/desktop/tauri/PRIMARY-LOGS.md
[tauri]: https://github.com/agi-friendly/super-git/tree/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/desktop/tauri
[writer]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/desktop/tauri/WRITER-LAB.md#work-history
