---
name: "Super Git historical desktop prototype"
status: "draft"
tags: ["portal-dnl", "super-git", "screen", "decision"]
paths:
  "@project.md": "{@DNL-super-git}/README.md"
  "@current-navigation.md": "{@DNL-super-git}/screen/navigation.md"
  "@prototype-html": "{@DNL-super-git}/screen/prototypes/commit-draft-layout.html"
  "@bookmark-html": "{@DNL-super-git}/screen/prototypes/bookmark-retention.html"
---

# Historical desktop prototype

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

For verified source navigation at the fixed product baseline use
`@current-navigation.md`; return to `@project.md` for scope and sources.
