# Super Git source documentation review

This [working bundle](README.md) compares **71 tracked Markdown files** at
[Super Git main 3753b45](https://github.com/agi-friendly/super-git/tree/3753b45f912f2c2c844665be5a64c2f5b3daf2b2)
with the [product](../../DNL-agi-friendly/products/DNL-product-super-git/README.md)
and [project](../../DNL-agi-friendly/products/DNL-product-super-git/projects/DNL-super-git/README.md)
routes. The review proposes where to look and which claims to check.
All originals stay in place. The bundle remains `not-ready`. Runtime behavior
is **UNVERIFIED** by this inventory.

## Decisions for the next review

| Proposed treatment | Files | How to use the row |
| --- | ---: | --- |
| Keep | 13 | Link to the maintained instructions or contract in source. |
| Absorb | 13 | Check whether DNL already covers the reason or concept. Propose only the missing claim. |
| Split | 16 | Separate durable reasoning for DNL from commands, tests and precise behavior in source. |
| History | 21 | Preserve the decision or dated evidence for questions about past work. |
| Retire | 3 | Flag a stale statement for removal from current guidance. Preserve the original plan and its date. |
| Hold | 5 | Wait for the stated decision or evidence before expanding the route. |

Each file has one primary treatment. Any later extraction needs its own
claim review against the selected revision and the applicable app role.
These proposals leave source instructions and [prior claim decisions](claim-review.md) intact.

## Questions worth carrying forward

- **Can a draft have several pins?** In the Tauri guide under *Pin to Draft*, one action adds one commit reference. A saved draft can retain several. Repeating a pin does not extend its 24-hour period. Check this distinction against SG-P06 before editing the product glossary.
- **Does closing a tab change the target?** ADR 0029 allows the pinned target to outlive its tab. A confirmed layout changes a saved space. Check SG-P03 with separate examples for closing a tab and updating a space.
- **Which Work History?** ADR 0007 records the earlier Mac trial. The Tauri Writer Lab guide distinguishes a journal entry from live verification and excludes multi-repository runs. Keep the two evidence models separate in SG-P08.
- **What if a plan calls itself active?** The opening status of three older plans conflicts with the CLI reference on history editing. Look up *Dropping commits* and *Reordering commits* there before using plan text. CLI support alone says nothing about the ordinary desktop.

## Reproduce the inventory

From the Super Git source repository, list tracked paths and inspect a file at the same revision.

```sh
rev=3753b45f912f2c2c844665be5a64c2f5b3daf2b2
git ls-tree -r --name-only "$rev" | grep -Ei '\.(md|markdown)$'
read -r path  # Enter one source path from the table below.
git show "$rev:$path"
```

The rows follow Git's path order. The review used headings, status,
scope and decision text, with targeted comparisons across documents.
For a newer revision, compare the path list **and** changed content
before reusing any treatment.

### Entry points and desktop guides

| Source path | Treatment | Reason and next route |
| --- | --- | --- |
| `AGENTS.md` | Split | Project contributors need the source read order and gates. Give DNL readers a task index that preserves those prerequisites. |
| `README.md` | Keep | Use the public overview to choose CLI, AppKit trial or Tauri before following a launcher. |
| `desktop/tauri/BLAME-INTEGRATION.md` | Keep | Keep the committed viewer ticket, range limits and native acceptance checklist with Blame. |
| `desktop/tauri/FETCH.md` | Split | Product vocabulary should separate offline Open Tabs review from transfer. Keep fixture and transport checks in source. |
| `desktop/tauri/MANAGER-BRANCHES.md` | Keep | Keep the macOS Manager Practice branch panel and reproduction steps distinct from the standalone inspector. |
| `desktop/tauri/MANAGER-TIMING.md` | Keep | Use generated profile timings for diagnosis only. Keep the ordinary packaged checks as the acceptance baseline. |
| `desktop/tauri/PARTIAL-FAMILY-MODEL.md` | Hold | The macOS metadata model is test-only. Revisit when ordinary registration has a supported partial-family contract. |
| `desktop/tauri/PRIMARY-LOGS.md` | Split | Project navigation should distinguish the isolated Primary Refs example from the standard macOS route. Retain its proof procedure. |
| `desktop/tauri/RANGE-TRACE-PREWORK.md` | Split | Product terms should distinguish last-change attribution from line history. Keep Trace eligibility and reader checks here. |
| `desktop/tauri/README.md` | Keep | Start here for Tauri roles, supported controls, locked builds and packaged checks on each OS. |
| `desktop/tauri/SELECTED-CHECKOUT.md` | Split | Product intent distinguishes a temporary main read from a saved receipt. Keep fresh consent and physical acceptance steps here. |
| `desktop/tauri/WORK-CHANGES.md` | Keep | Use two matching synthetic histories to test whether Changes follows the pin. Check Windows acceptance separately. |
| `desktop/tauri/WRITER-LAB.md` | Split | Project navigation should identify read-only journal evidence in Writer Lab. Keep the macOS write fixtures and test gates here. |
| `desktop/tauri/branch-practice/README.md` | Keep | Use the isolated macOS table to test detached rows, shared tips and date ordering. |
| `desktop/tauri/changes-practice/README.md` | Keep | Use the sample to distinguish staged and working versions. Follow the platform-specific checks. |
| `desktop/tauri/partial-practice/README.md` | Keep | Use the generated macOS family to test one chosen HEAD with unavailable siblings. |
| `docs/README.md` | Keep | Use the source index to choose a contract, an architecture decision record (ADR) or an older plan. |

### Architecture decision records

| Source path | Treatment | Reason and next route |
| --- | --- | --- |
| `docs/adr/0001-cli-first.md` | History | Preserve why the CLI preceded the UI. The later desktop direction belongs with ADR 0028. |
| `docs/adr/0002-desktop-history.md` | History | The read-only AppKit prototype tested resuming a task. Its open framework choice predates ADR 0028. |
| `docs/adr/0003-local-commit.md` | History | Preserve why the first Mac commit used the complete index. ADR 0004 extends the selection model. |
| `docs/adr/0004-selective-staging.md` | Absorb | Product decisions can explain why staging a working version and committing an index version require separate choices. |
| `docs/adr/0005-linked-work.md` | Absorb | Product vocabulary should explain why a named link requires explicit endpoints even when messages match. |
| `docs/adr/0006-work-commit.md` | History | Preserve the Mac trial's independent outcomes and retry rationale. Do not infer an ordinary Tauri multi-repository writer. |
| `docs/adr/0007-work-history.md` | History | Keep the Mac trial's timestamped run journal separate from Tauri Writer Lab's recorded attempts. |
| `docs/adr/0008-space-overview.md` | Split | Product vocabulary should separate local status, cached comparison and server knowledge. Leave the early tab limit in trial history. |
| `docs/adr/0009-reviewed-space-fetch.md` | History | Preserve the trial's local transport and grouping rationale. Check the Tauri Fetch guide for ordinary scope. |
| `docs/adr/0010-reviewed-https-fetch.md` | History | Retain the Mac HTTPS trial's separate review and transfer decisions in their original context. |
| `docs/adr/0011-incremental-fetch.md` | History | Keep the incremental transfer rationale with the trial that established its verified baseline. |
| `docs/adr/0012-interest-cues.md` | Hold | Check current product intent and implementation before carrying independent interest cues and saved watch semantics into Tauri. |
| `docs/adr/0013-reference-history.md` | Absorb | Product vocabulary should explain why viewing a local ref leaves HEAD and the pinned task alone. |
| `docs/adr/0014-review-checkpoints.md` | Hold | The Mac trial records acknowledgement of a scope. Verify support before describing checkpoints on other surfaces. |
| `docs/adr/0015-unified-trial.md` | Split | Project testing should explain why fixtures live outside development trees. Keep the older trial's launch flow in source. |
| `docs/adr/0016-repo-manager.md` | Absorb | Product decisions should distinguish registration, live tabs and named ordered membership. Check current limits in Tauri. |
| `docs/adr/0017-manager-navigation.md` | Absorb | Product UX can explain why browsing a catalog and editing a layout need different space and order controls. |
| `docs/adr/0018-repository-discovery.md` | Absorb | Product decisions should distinguish choosing a parent, initiating discovery and registering selected results. |
| `docs/adr/0019-log-selection.md` | Split | Product UX should separate transient multi-selection from the saved cursor. Keep trial-specific copy controls and checks local. |
| `docs/adr/0020-manager-usability.md` | Absorb | Product decisions should distinguish catalog order, tab order and saved order. Confirm current search budgets independently. |
| `docs/adr/0021-desktop-filter-safety.md` | Split | Project testing should explain the difference between unused configuration and applicable conversion rules. Keep fixtures and refusal checks local. |
| `docs/adr/0022-checkout-verification.md` | Absorb | Project architecture should identify the shared identity checks behind direct selection and search. Keep exact validation in source. |
| `docs/adr/0023-work-navigation.md` | Absorb | Product UX can explain why a tab alias must leave checkout identity and other tabs' reading state intact. |
| `docs/adr/0024-responsive-manager.md` | Absorb | Project architecture can explain why a saved catalog remains browsable during checks and why late replies need validation. |
| `docs/adr/0025-family-catalog.md` | Hold | ADR 0029 excludes automatic tracking. Reconcile the Mac trial's continuing consent model before proposing it elsewhere. |
| `docs/adr/0026-changes.md` | Absorb | Product vocabulary should tie staged and working comparisons to the pinned checkout even while another log is visible. |
| `docs/adr/0027-revision-files.md` | Absorb | Product vocabulary should distinguish a fixed revision from the working directory. Check current viewer modes in Tauri. |
| `docs/adr/0028-tauri-log.md` | Absorb | Product decisions can explain shared desktop behavior, separate native checks and the independent Rust workspace. |
| `docs/adr/0029-tauri-workspace.md` | Split | Product decisions should separate saved layout, live state and authority. Keep native grants and platform limits in source. |

### Project contracts, guides and archive

| Source path | Treatment | Reason and next route |
| --- | --- | --- |
| `docs/architecture.md` | Split | Project architecture should route by core, CLI, AppKit and Tauri ownership. Keep exact protocols and worker contracts local. |
| `docs/archive/original-notes/README.md` | History | Preserve the early research index as background. Use the current product routes for direction. |
| `docs/command-reference.md` | Keep | Use current CLI flags, JSON envelopes, operation limits and confirmation requirements. |
| `docs/contributing/commit-messages.md` | Split | Project Git guidance should point to the reasons, verification and deferrals a commit records. Keep formatting rules in source. |
| `docs/desktop-parity.md` | Split | Project verification should flag the dated migration baseline and later additions. Keep parity tables and retirement checks in source. |
| `docs/desktop.md` | Keep | Use this guide for AppKit launch, review, commit and verification. Keep its profile separate from Tauri. |
| `docs/getting-started.md` | Keep | Use the CLI toolchain, setup and first-run checks from the selected source revision. |

### Early proposals, plans and review snapshots

| Source path | Treatment | Reason and next route |
| --- | --- | --- |
| `docs/internal/idea/2026-06-07-safe-branch-refresh.md` | Hold | Temporary worktree refresh remains an idea. Require a reviewed design before treating it as a supported workflow. |
| `docs/internal/plans/2026-06-03-c3-e-inspect-guardrails.md` | History | Retain the inspection design checkpoint. Resolve schema versions through the CLI reference. |
| `docs/internal/plans/2026-06-03-c4-0-preview-execute-undo-contract.md` | History | Keep the original write lifecycle rationale. Check undo eligibility against the current action. |
| `docs/internal/plans/2026-06-03-public-docs-refresh.md` | History | Keep the old reorganization checklist with the archive it explains. Use the live source index for navigation. |
| `docs/internal/plans/2026-06-06-global-config-and-saved-repositories.md` | History | Preserve why app configuration preceded creation previews. Check current registry behavior in the CLI docs. |
| `docs/internal/plans/2026-06-07-c6-0-worktree-create-preview-contract.md` | History | Keep the initial creation plan as context for family and target checks. Use the current action contract. |
| `docs/internal/plans/2026-06-07-c7-0-worktree-remove-preview-contract.md` | History | Retain the removal preview rationale and its distinction from creation undo. |
| `docs/internal/plans/2026-06-07-c7-c-worktree-remove-confirmation-contract.md` | History | Preserve why separate confirmation still requires fresh target checks. Use the current CLI schema. |
| `docs/internal/plans/2026-06-10-c8-0-history-edit-preview-contract.md` | Retire | Retire the opening claim of no history-edit support from current guidance. The CLI reference documents preview and execution. |
| `docs/internal/plans/2026-06-12-c8-drop-history-edit-contract.md` | Retire | Retire the opening claim of no drop support from current guidance. The CLI reference documents its confirmation and undo flow. |
| `docs/internal/plans/2026-06-12-c9-0-conflict-prediction-contract.md` | Retire | Retire the original exclusion of drop and reorder as a current scope statement. Retain the predictor design. |
| `docs/internal/plans/2026-06-13-c8-reorder-history-edit-contract.md` | History | Preserve the reason to require tree-preserving reorder. Use the current CLI reference for allowed combinations. |
| `docs/internal/plans/2026-12-26-commit-preview.md` | History | Keep the initial single-index proposal behind ADRs 0003 and 0004. |
| `docs/internal/reviews/2026-06-10-full-project-review.md` | History | Preserve the dated review with its incomplete verification. Recheck individual findings before reuse. |
| `docs/internal/reviews/2026-06-13-c8-drop-series-review.md` | History | Keep the drop review tied to its original range. Recheck suggested cases against current tests. |
| `docs/internal/reviews/2026-06-14-c8-reorder-series-review.md` | History | Keep the reorder review tied to its original range. Revalidate findings before treating them as open. |

### Roadmap and safety model

| Source path | Treatment | Reason and next route |
| --- | --- | --- |
| `docs/roadmap.md` | Split | Product decisions can explain changes in priority. Keep current stage tracking, open gates and implementation status here. |
| `docs/safety-model.md` | Split | Project guidance should route to the action-specific write and recovery contracts. Keep the actual rules and limits in source. |
