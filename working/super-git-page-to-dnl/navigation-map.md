# Screen and source navigation — candidate map

Source baseline: [Super Git main 3753b45](https://github.com/agi-friendly/super-git/tree/3753b45f912f2c2c844665be5a64c2f5b3daf2b2). Source paths below are relative to that product repository, not this DNL repository. This map is a routing aid, not a verification run or current executable instruction.

> **2026-12-31 review.** This is the original intake map. Use the
> [reviewed screen routes](../../DNL-agi-friendly/products/DNL-product-super-git/projects/DNL-super-git/screen/navigation.md)
> and [role-specific checks](../../DNL-agi-friendly/products/DNL-product-super-git/projects/DNL-super-git/build-test/README.md)
> for implementation work. The intake grouped some Practice controls and
> test modules with ordinary navigation. In particular, do not use the
> Branch Manager, patch export or test-only HEADs entries below as evidence
> of ordinary behavior.

## Suggested first five minutes for a new AI agent

1. Identify the task type: log reading, repository organization, local draft or changes review, committed-file investigation, or a proposed write/network action.
2. Read the product checkout's `AGENTS.md` and entry documentation. Confirm the requested branch/revision and role; do not assume the product main has a local trial feature.
3. Start with `desktop/tauri/README.md`. Its sections describe current launch/role boundaries. Use `docs/desktop-parity.md` as historical mapping to the AppKit baseline, not a current Tauri readiness table. `docs/desktop.md` describes that older shell.
4. Identify the active checkout, viewed scope, profile and pinned Work Target. Do not equate a row selected in another tab with a pending mutation destination.
5. Follow the reviewed screen routes above to the owning frontend and native boundary, then the Rust core as needed. Read only the relevant files. If there is runtime uncertainty, name it; do not turn a test definition into a result.

## Screen routes (source and README inspection, not a physical GUI check)

All frontend routes below start at `desktop/tauri/web/src/`; native routes start at `desktop/tauri/src/`.

| Surface and intent | Frontend entry points | Native entry points / contract | Scope and caveat |
| --- | --- | --- | --- |
| Work / log: read and navigate | app.ts, history.ts, graph.ts, ime.ts, ref_picker.ts | reader.rs, session.rs, navigation.rs, reader/guard/workspace.rs | Ordinary log, bounded pages, local refs. A jump/return is a reading position, not checkout. |
| Find Action and branch/tag browsing | action_palette.ts, ref_picker.ts, branches.ts | session/branches.rs, navigation.rs | Existing command discoverability, selection/scope gating, IME; no new permission from search. |
| Manager and saved Spaces | manager.ts, tracking.ts | organizer.rs, discovery.rs, organizer/proposal.rs, workspace/model.rs, workspace/store.rs | Registration, approved root discovery on Mac; ordinary Windows direct choice differs. Catalog, space, tabs and target are distinct. |
| Read-only partial family fallback | main_only.ts, primary_logs.ts | organizer/main_only.rs, organizer/main_only/picker.rs, worker/main_only.rs | Mac explicit owner selection, default Cancel, separate approved main-only scope. Linked records unverified; no full family grant. Partial Family Practice remains distinct. |
| Overview and registered Worktree HEADs | overview.ts, worktree_heads.ts, branch_table.ts | overview.rs, organizer/heads.rs, session/branches.rs | Read observed local facts; unavailable and unchecked are meaningful. Branch Manager Practice is separate. |
| Work Target, draft, selected files | draft.ts, file_choices.ts, changes.ts, selection_review.ts | workspace/drafts.rs, changes.rs, session/reviews.rs, preview.rs | Draft separate from Git; ordinary Mac review is not Stage or Commit execution. |
| Commit details and following selection | single_follow.ts, follow_paths.css, selected_files.ts, selection_history.ts, quicklook.ts | revision.rs, revision/statistics.rs, session/single.rs, session/selected.rs | Follow current selection or pin viewer explicitly. First-parent/root semantics and bounded selected rows; combined/main-only may lack actions. |
| File viewer, diff, blame | revision.ts, file_lines.ts, patch_reader.ts, split_view.ts, blame.ts | revision/single.rs, revision/blame.rs, revision/viewer.rs, session/patch.rs | Committed revision reading; distinguish last edit for selection from full trace (Practice scope). |
| Copy Context, bookmarks, pins and links | copy_context.ts, bookmarks.ts, draft_pins.ts, links.ts | bookmarks.rs, bookmarks/pins.rs, links.rs, workspace/drafts.rs | Local selected context/reference state. Explicit copy; no AI transmission or extra Git grant. |
| Combined HEADs | combined.ts | combined.rs | Deliberate bounded two-source view, not all repositories or joint execution. |
| Writer Lab Work History (read-only inspection) | work_history.ts | writer/history.rs, writer/history/evidence.rs | Writer Lab primary window only. Record evidence inspection, not an execution, retry or recovery command. Source: WRITER-LAB.md, Work History section. |
| Fetch review and staged review experiments | fetch_review.ts, writer.ts, preview.ts | fetch.rs, writer.rs, writer/guard.rs, writer/journal.rs | Ordinary standard has no Git network/write controls. Separate generated fixtures and native consent gate in specific labs only. |

For implementation internals, enter `crates/super-git-core/src/git/` or `crates/super-git-core/src/config/` from the corresponding native route. Keep implementation contracts in the product repository. Relevant linked product documents: `desktop/tauri/WORK-CHANGES.md`, `WRITER-LAB.md`, `FETCH.md`, `PRIMARY-LOGS.md`, `SELECTED-CHECKOUT.md`, `PARTIAL-FAMILY-MODEL.md`, `BLAME-INTEGRATION.md`, `RANGE-TRACE-PREWORK.md`, `MANAGER-BRANCHES.md`, `MANAGER-TIMING.md`.

## Capability classification for onboarding

These are source-level observations at the named main revision. "Main included"
means code and documentation exist in that Git revision, not a release claim.

| Category | What a new agent may assume from this source baseline |
| --- | --- |
| Main included, standard ordinary read or profile state | Log paging and jump/return, local refs, Find Action, registration/Manager/Spaces, separate pinned Work Target and draft, selected committed paths and diff reading, file history/blame/last-edits inspection, bookmarks and draft pins, selected-context copy, bounded Combined HEADs, registered Worktree HEADs. Check each specific action's selection and role guard. |
| Main included, platform-restricted ordinary scope | macOS native main-once/main-only picker and read, offline Fetch review, and narrow pinned-checkout/staged review. These are not general member or network/write grants; review exact native command requirements. |
| Main included, separate Practice or research scope | Partial Family Practice, Branch Manager/Worktree Practice, Changes Practice, selected-line trace, Writer/Stage Practice (including read-only Work History) and Fetch Practice. Committed patch preview/save is macOS Manager Practice only, not ordinary Organizer. Practice roles are separate built executables or test/fixture scopes; evidence there does not admit real repositories or ordinary operations. |
| Ordinary unavailable or not fully supported | Git writes/network operations in standard build, ordinary Windows Changes/write operations, macOS-only main fallback on Windows, general real-account authentication, and general production partial-family admission. Do not imply support from an earlier Swift workflow. |
| Proposed or not established in this baseline | Full multi-repo commit, general rebase/cherry-pick workflows, automated repair/cleanup/fetch, beginner presets, external AI/IDE integration, shipping updater/signing. See the open questions and product source for future scope. |
| Separate local candidate (not main) | 0c3e1f2 is local and not an ancestor of the selected main revision. Do not merge it into product facts or imply its verification was repeated here. |

## Reading the screen concepts

- Work: tab/space controls plus log scope, selected rows, active commit and lower change/file area; Work Target/draft should remain visible independently.
- Manager: browse/filter catalog and spaces, inspect main/linked hierarchy, choose exact folders for registration. A space consists of worktree identities, not matching branch names.
- A committed revision viewer is not the working-copy Changes viewer. A pinned viewer is not a following viewer. A profile is application state, not Git history.
- Source documentation describes separate standard, Manager Practice, Writer/Stage Practice, Fetch Practice, Branch/Worktree and Changes roles. A hidden synthetic test cannot establish ordinary authority or physical accessibility.
- No private screenshots are included. Reusable future visual references should use synthetic repositories, dated screenshots or diagrams with labels, and distinguish mockups from real builds. Add them only after explicit evidence review.
