# Product model and decisions — candidate knowledge

This is working source material, not canonical. Date of intake: 2026-12-30. See the baseline in README. Product intent comes from the planning and review Pages dated December 25–29; source claims refer to the fixed main revision.

## Product purpose and decision rules

- Fast and ready to use for experienced developers who repeatedly open history, compare changes and move among worktrees. A single folder should be useful without creating a named workspace first.
- Keep powerful operations discoverable without a crowded UI. The chosen default should be usable immediately; customization should address observed repeated friction. Compare task completion and input correctness, not just appearance.
- Design toward novices, ordinary developers and advanced users; test the advanced daily workflow first. Presets and a simplified beginner experience remain proposals. English Git terms stay visible; localized explanations and Korean/English search aliases can help people locate the same controls.
- A human chooses what ships. AI can use ordinary accessible controls and receive selected context; it gains no special permission to execute writes. Basic Git workflows must not depend on an AI account.
- Preserve CLI-first Rust safety guarantees and explicit intended target even as GUI technology changes. Tauri is the chosen direction after cross-platform trials, not a guarantee of Windows parity or Linux support. AppKit is the earlier macOS prototype.

## Shared glossary / identity model

| Term | Meaning and distinction |
| --- | --- |
| Repository family | One main checkout and its linked worktrees associated through verified common metadata; similar names and branch names do not establish identity. Favorites are family-level, represented by the main worktree. |
| Main / Linked Worktree | Distinct working directories and actual checkout HEADs. A linked worktree can be unavailable while a healthy selected checkout still deserves explicit review. Never silently substitute a sibling. |
| Catalog / Repo Manager | Profile-local registrations and organization. Forget is a local registration removal, not a deletion of Git files, history, branch or worktree. |
| Open Tabs | Ordered, currently open checkouts; may be temporary. Closing a tab does not delete repository data or necessarily release the Work Target. |
| Repo Space | Named, ordered reusable membership of specific worktrees, including shared members across spaces. Stored membership differs from temporary tabs and current log/operation selection. |
| Checkout / View | Checkout is the actual local HEAD. View is the log scope (HEAD, branch, tag, cached tracking ref, All Commits). Viewing a ref never checks it out. |
| Work Target / Draft | Explicit pinned destination for a local draft; independent of viewed log or selected commit. The draft is local application state; a file checkbox is not Git staging. |
| Combined | Deliberate multi-source reading scope, separate from the pinned target. Source identity plus full commit ID matters; do not infer shared work from a title or timestamp. |
| Changes | Inspect local versions: HEAD to index (staged), index to working tree (unstaged). Mixed edits may require both comparisons. |
| Files | Inspect committed files at a selected revision or HEAD; file/folder history, diffs, blame and line investigation are separate operations. Last edit attribution is not a full ancestry trace. |
| Bookmark / Pin / Linked Work | Bookmark preserves a place to revisit; Pin links a reference to a saved draft; Linked Work groups explicitly related commits. These are local records, not changes to Git commits. |

## Safety and user experience invariants

- Opening, browsing, switching space, searching, changing selection and inspecting an old commit must not move the real HEAD, change a pinned draft, stage, commit, fetch or delete anything.
- A saved reference is a hint until its original source/scope is reverified. Unknown, unavailable, stale and unchecked are never synonyms for clean. Cached tracking refs are not proof of remote state.
- A local action preview and approval bind to the concrete target and exact observed versions. Partial outcomes need individual results; never retry a previously completed operation merely because another target failed. Execution and recovery are separate from browsing and require authorized roles.
- Context copied for a human or AI should be explicit and minimal: source/commit/selected relative files, not unrestricted repository or credentials. Preview what will be copied; user controls subsequent sharing.
- Bookmark and Pin product policy (December 27): one save, initial 24-hour expiry, no extension from reading, switching or committing. Individual period vs future default are separate choices. Actual implementation differs: bookmarks offer bounded period choices; first Pin implementation remains fixed 24 hours and needs a nonblank saved draft. The reference expires. Expiry leaves the draft, Work Target and Git data intact. See the [reviewed model](../../DNL-agi-friendly/products/DNL-product-super-git/domains/product-model.md) for scope, counts and deadlines.
- A missing or unverified worktree is diagnostic information, not permission to repair or remove it. A commit's date is not the date a developer last worked in a worktree, and age alone does not prove that a branch is safe to delete.

## Owning evidence

Public source: [fixed revision](https://github.com/agi-friendly/super-git/tree/3753b45f912f2c2c844665be5a64c2f5b3daf2b2), especially `desktop/tauri/README.md`, `docs/safety-model.md`, and the modules in navigation-map.md. Later changed behavior requires fresh review; the historical design discussion is not sufficient proof.
