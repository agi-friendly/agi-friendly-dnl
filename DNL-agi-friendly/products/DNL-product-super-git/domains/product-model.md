---
name: "Super Git product model and decisions"
status: "draft"
tags: ["guide-dnl", "decision", "super-git"]
paths:
  "@super-git.md": "{@DNL-product-super-git}/README.md"
  "@project.md": "{@DNL-super-git}/README.md"
  "@desktop": "{@super-git}/desktop/tauri/README.md"
  "@navigation.md": "{@DNL-super-git}/screen/navigation.md"
---

# Super Git product model and decisions

Start with `@super-git.md` for context and `@navigation.md` for the source
and screen routes. This document records durable product decisions, not a
release checklist. Product planning evidence is from the direction, Work and
Repo Manager decisions of 2026-12-25–29. Implementation notes refer to
`@desktop` at the revision recorded in `@project.md`.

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
| Open Tabs | Ordered, currently open checkout list. Closing the target tab preserves the Work Target. Show Target can reopen it when a slot is available. |
| Repo Space | Named, ordered membership of specific worktrees. Members may be shared across spaces. Saved membership is separate from temporary tabs, current selection and review scope. |
| Checkout / View | Actual local HEAD versus the log scope: HEAD, branch, tag, cached tracking ref or All Commits. Viewing a ref does not check it out. |
| Work Target / Draft | A profile has one Work Target once chosen. Each registered checkout can have its own saved draft, even in the same family. Viewing another log never transfers the message. |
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

At `3753b45` a bookmark can last 24 hours, 3, 7 or 30 days, or indefinitely.
The period starts at the original save time. The default applies to future
bookmarks. Expired entries still count toward the 128 per profile.

**One saved draft can have many pins.** In the primary standard Organizer
or Manager Practice window, a pin action attaches one loaded commit to
one saved, nonblank draft. The source commit can come from another
tab or space.
The limit is 64 references across the profile,
including expired and unavailable ones. Each pin lasts 24 hours from its
first save. Pinning it again or changing the bookmark default leaves that
deadline unchanged.

Editing the same draft keeps its pins. Discarding and recreating identical
text creates a different draft. Old pins also become unavailable after an
explicit restore on a changed branch or HEAD. They remain removable.

For **Verify & Go**, return to the original target and load the original
commit row in its original scope. The deadline applies to the reference,
not to the draft message or Work Target. Pins do not insert message text.
Neither expiry nor removing a record clears the Git index, working files
or commit history. Expired or
unavailable records must not be treated as verified source references.

## Related work: two distinct reading concepts

Linked Work records an explicit local relation between selected commit
identities. Browse it from either side, and reverify before navigation.
Similar subject, timestamp or ticket alone does not establish a relation.
Unreachable or rewritten commits remain unresolved rather than remapped by
guesswork.

Combined HEADs is an optional pair of local history sources, the viewed
checkout and a different pinned Work Target, even outside Open Tabs.
Both sources use their actual local HEADs while the viewer may be reading
a tag or branch. Each row retains source and full commit ID.
If both checkouts contain the same commit, it appears once per checkout.
The two local observations are not a global chronology or a joint commit.
Opening or filtering the pair leaves the Work Target and draft unchanged.

See Organizer, Commit bookmarks, Pin to Draft and Investigate related
work in `@desktop`. These observations come from source inspection.
