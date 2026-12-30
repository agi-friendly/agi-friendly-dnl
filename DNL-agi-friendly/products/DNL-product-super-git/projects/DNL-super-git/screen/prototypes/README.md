---
name: "Super Git historical desktop prototypes"
status: "draft"
tags: ["portal-dnl", "super-git", "screen", "decision"]
paths:
  "@project.md": "{@DNL-super-git}/README.md"
  "@current-navigation.md": "{@DNL-super-git}/screen/navigation.md"
  "@prototype-html": "{@DNL-super-git}/screen/prototypes/commit-draft-layout.html"
  "@spaces-html": "{@DNL-super-git}/screen/prototypes/open-tabs-repo-spaces.html"
  "@bookmark-html": "{@DNL-super-git}/screen/prototypes/bookmark-retention.html"
---

# Historical desktop prototypes

## Commit-draft layout study

The December 25, 2026 screen-concept discussion explored keeping the viewed
log separate from the pinned commit target while comparing bottom and
right-side commit-draft layouts. This self-contained HTML adaptation
`@prototype-html` recreates those interactions using entirely fictional
repositories, files, commit labels and messages.

It is a historical design reference, not the current app, screenshot,
source-derived UI evidence, or approval of additional features. The
illustrated filters, layout controls, draft preview and pinned sample
diffs only change this mock page's temporary state. They do not execute
Git, access repositories, transmit data or persist state. The mock
contains no external scripts or resources.

## Bookmark retention study

A later December 27 design discussion illustrated setting one bookmark's
retention independently of the default for new bookmarks.
`@bookmark-html` is a self-contained fictional interaction study of that
distinction. It shows only durations, not real expiration, clocks or draft
pins. In particular it does not claim that current draft-pin retention is
customizable. The same historical, non-executing status applies.

## Open Tabs and Repo Spaces

The December 26–27 design review asked whether naming a space could wait
until someone had a useful set of folders. In `@spaces-html`, start with
**Open** or double-click a folder name. Open a second folder, change the
order, then use **Save Tabs as Repo Space**. Close a tab and reopen the
saved space to compare membership with the temporary list.

Alternatively, use **+ New space**. Select a linked checkout using the
feature filter, clear the filter and add a main checkout. Cancel once to
check that no empty space appears. Try switching spaces while editing a
draft. Only **Set as Work Target** changes an existing target.

This adaptation uses fictional worktrees and in-memory drafts. It models
neither restart persistence nor Git operations. No personal settings or
real repository data are required.

For verified source navigation at the fixed product baseline use
`@current-navigation.md`; return to `@project.md` for scope and sources.
