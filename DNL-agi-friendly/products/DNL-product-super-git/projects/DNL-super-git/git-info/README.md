---
name: "Super Git contributor commits"
status: "draft"
tags: ["portal-dnl", "guide-dnl", "super-git", "git"]
paths:
  "@project.md": "{@DNL-super-git}/README.md"
  "@build-test.md": "{@DNL-super-git}/build-test/README.md"
  "@source": "{@super-git}"
---

# Super Git contributor commits

Use this route for changes to the Super Git source repository. For the
product's own Stage and Commit behavior, return to `@project.md`.

At `3753b45`, `@source/AGENTS.md` and
`@source/docs/contributing/commit-messages.md` give the following guidance.

1. Confirm the intended checkout, branch and existing changes. Preserve
   unrelated edits. Keep each commit focused on one reviewable change.
2. If the safety contract changes, update `@source/docs/safety-model.md`,
   `@source/docs/architecture.md` and `@source/docs/roadmap.md` together
   with that change.
3. Choose checks from `@build-test.md`. Review the staged diff. Use a short
   subject such as `fix(manager): ignore stale tab results`. A trivial
   correction can stand alone. For nontrivial work, explain the reason,
   risks, checks actually run and deliberately deferred work in the body.

The source guides describe commit conventions. Confirm the intended
integration target and permission before merging or publishing.
