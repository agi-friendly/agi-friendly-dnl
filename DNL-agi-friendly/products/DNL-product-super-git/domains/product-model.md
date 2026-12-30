---
name: "Super Git product model and decisions"
status: "draft"
tags: ["guide-dnl", "decision", "super-git"]
paths:
  "@super-git.md": "{@DNL-product-super-git}/README.md"
  "@navigation.md": "{@DNL-super-git}/screen/navigation.md"
---

# Super Git product model and decisions

Start with `@super-git.md` for context and `@navigation.md` for the source
and screen routes. This document records durable product decisions, not a
release checklist. Product planning evidence is from the direction, Work and
Repo Manager decisions of 2026-12-25–29. Implemented behavior is checked
against the public [source baseline][source], especially its [desktop guide][desktop].

## Product purpose and boundaries

Make common daily Git tasks fast and ready to use: start with a folder,
return to earlier work, inspect another history while preparing a change.
Favor real task completion, readable state, keyboard input and discoverability
over visual polish. Advanced daily use comes first; the longer-term audience
includes ordinary developers and Git beginners. Simple defaults are important;
expert functions should remain findable without a crowded interface.

Git terminology in English stays identifiable. Localized explanatory help is
a product direction, not a claim of complete language coverage. Basic Git
workflows should not require an AI account. Humans decide the release and
approval boundaries; AI should be able to read the same ordinary UI and use
explicitly chosen context without receiving an additional execution privilege.
Super Git does not depend on DNL at runtime.

Tauri is the chosen desktop direction for macOS and Windows with a shared
Rust core. The earlier macOS AppKit trial remains separate at this revision.
This choice does not establish Windows parity, Linux support, shipping status
or native input/accessibility acceptance on every platform.

## Concepts and independence

| Concept | Meaning |
| --- | --- |
| Repository family | A main checkout and its linked worktrees associated by verified common metadata, not by a matching folder or branch name. A favorite represents the family through the main worktree. |
| Main / Linked Worktree | Distinct physical checkouts with actual local HEADs. Missing and unverified siblings do not become equivalent to a verified main. Never substitute one silently. |
| Catalog / Repo Manager | Profile-local registration and organization. Forget is local registration removal, not deletion of Git files, branches or worktrees. |
| Open Tabs | Ordered, currently open checkout list. Closing a tab does not delete data or necessarily release its pinned target. |
| Repo Space | Named, ordered membership of specific worktrees. Members may be shared across spaces. Saved membership is separate from temporary tabs, current selection and review scope. |
| Checkout / View | Actual local HEAD versus the log scope: HEAD, branch, tag, cached tracking ref or All Commits. Viewing a ref does not check it out. |
| Work Target / Draft | The explicit local pin and saved draft; independent of the viewed log and selected row. Local choices do not stage files. |
| Changes / Files | Changes compares working versions with index and HEAD. Files inspects a committed revision. A working version, a staged version and a committed version are distinct. |
| Bookmark / Pin / Linked Work | A place to revisit, one of potentially many references attached to a saved draft, and an explicitly named relationship between commits. None rewrites Git history. |

Switching a space, moving a reading position or selecting another commit
must not change actual HEAD, transfer a draft, fetch or start Git writes.
A stored identity or cached tracking ref can be stale. A saved reading hint
must be reverified; missing, unknown and unavailable are not clean states.

## Bookmark and draft-reference policy

The agreed default (2026-12-27) is to save once for 24 hours. Reading,
switching, writing a draft or committing should not restart the clock.
A change to one record and a change to the future default are distinct.
The policy allows a person to choose a retention period or keep an item,
without affecting Git data when the reference expires.

At [3753b45][desktop], commit bookmarks let the user change a period
from the original save time and optionally set a default for new bookmarks.

**One saved draft can have many pins.** In the primary standard Organizer
or Manager Practice window, a pin action attaches one loaded commit to
one saved, nonblank draft. The limit is 64 references across the profile,
including expired and unavailable ones. Each pin lasts 24 hours from its
first save. Pinning it again or changing the bookmark default leaves that
deadline unchanged.

Editing the same draft keeps its pins. Discarding and recreating identical
text creates a different draft. Old pins also become unavailable after an
explicit restore on a changed branch or HEAD. They remain removable.

Pins do not insert message text. Neither expiry nor removing a record
clears the Git index, working files or commit history. Expired or
unavailable records must not be treated as verified source references.

## Related work: two distinct reading concepts

Linked Work records an explicit local relation between selected commit
identities. Browse it from either side, and reverify before navigation.
Similar subject, timestamp or ticket alone does not establish a relation.
Unreachable or rewritten commits remain unresolved rather than remapped by
guesswork.

Combined HEADs is an optional pair of local history sources, the viewed
checkout and pinned Work Target. Each row retains source and full commit ID.
If both checkouts contain the same commit, it appears once per checkout.
The two local observations are not a global chronology or a joint commit.
Opening or filtering the pair leaves the Work Target and draft unchanged.

Source: the [desktop guide][desktop], sections Organizer, Commit bookmarks,
Pin to Draft, and Investigate related work. This is source-inspected scope;
no new runtime check was performed for this DNL entry.

[source]: https://github.com/agi-friendly/super-git/tree/3753b45f912f2c2c844665be5a64c2f5b3daf2b2
[desktop]: https://github.com/agi-friendly/super-git/blob/3753b45f912f2c2c844665be5a64c2f5b3daf2b2/desktop/tauri/README.md
