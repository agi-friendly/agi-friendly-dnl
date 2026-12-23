---
name: "working -> DNL promotion guide"
status: "draft"
tags: ["guide-dnl", "workflow-dnl"]
description:
  - "This document explains when and how working material becomes canonical DNL."
  - "It keeps main routers focused on current truth and moves background or raw source material out of default routes."
paths:
  "@workflow-root.md": "{@DNL-system}/workflow/README.md"
  "@concepts.md": "{@DNL-system}/workflow/concepts.md"
  "@working-authoring-rule.md": "{@DNL-system}/workflow/working-authoring-rule.md"
  "@working-to-archive.md": "{@DNL-system}/workflow/working-to-archive.md"
  "@multi-dnl-authority.md": "{@DNL-system}/authoring/rules/multi-dnl-authority.md"
  "@yaml-frontmatter-rule.md": "{@DNL-system}/authoring/rules/yaml-frontmatter-rule.md"
  "@doc-selection-rules.md": "{@DNL-system}/ai/doc-selection-rules.md"
---

# working -> DNL promotion guide

This document explains how to promote material from `working/` into canonical DNL.

Promotion is not copying a working README into a DNL folder.
Promotion means extracting the reusable knowledge, verifying it against current evidence, and rewiring active routes so future agents can find the canonical document without reading the raw bundle.

## Review one claim at a time

A review can inspect even a `not-ready` bundle. Report recommendations only.
Use the existing Promotion Notes or recurring batch log for any later approved
record. Give each claim a stable ID and cite its source at a revision, the
owning DNL section (or gap), the evidence and limits, and the reason for one
decision. Keep the decision separate from any later action and its revision.

| Decision | Evidence needed |
| --- | --- |
| `PROMOTE` | A reusable, supported claim is missing or needs correction. Name the proposed target and change. |
| `COVERED` | Current DNL already says the same thing. Cite the passage and check it against current evidence. |
| `OBSOLETE` | A later authoritative source supersedes this claim. Cite both versions. Review any needed correction as a separate claim. |
| `NO-VALUE` | The claim has no durable use. Explain why it can be left out. |
| `HOLD` | Evidence is insufficient or conflicts remain. State the missing check and what would reopen review. |

Trace static observations to the exact source or rule. Runtime claims need
an observed result with revision, environment and scope. A test definition
alone supports no claim about a run. Record unknowns as `UNVERIFIED`.
If required inputs cannot be read, defer the review without inferring a decision.
Reviewing, applying selected changes, closing the bundle and moving it to
archive each require authorization for that scope. Never infer one from another.

## Apply one approved claim from an open domain-work bundle

For mixed readiness, leave the bundle at `not-ready` (or its existing `ready`)
throughout. This path applies only to a named `PROMOTE` claim, never to the
whole bundle. A report alone grants no editing rights.

1. Require explicit owner approval for the claim, exact target sections,
   necessary route edits and recording the work. Recheck the current code,
   evidence and target at named revisions. Stop on drift, missing proof or
   any dependency on unresolved claims.
2. Check for concurrent work on the bundle and targets. Before editing,
   reserve the claim and target in shared Promotion Notes with the editor,
   approval scope, evidence, revisions and starting status. Confirm the
   reservation is visible and uncontested. If coordination is unavailable
   or work overlaps, stop. Bundle promoters must honor the same reservation.
3. Apply only that change under bundle promotion steps 2–6 below. Follow the draft rule,
   never grant `active`, and stop if the required edits exceed approval.
   Record the applied revision, route and QA results or interruption,
   unresolved work and release of the reservation. Leave interrupted edits
   visible for reconciliation before resuming.

End here. Keep all other claims and the bundle status unchanged. An applied
change counts for the lifetime of the bundle and rules out `closed-no-change`.
Any later whole-bundle promotion or closure requires a separate decision.

## Quick checklist for bundle promotion

Use this checklist for the whole bundle or a recurring batch. For a single approved domain-work claim, use the procedure above.

1. Read `@workflow-root.md` and this document together with authoring rules.
2. Treat `working/` as source material, not current truth.
3. Do not promote bundles with `DNL Status: not-ready`.
4. Treat `DNL Status: ready` as a promotion candidate, not automatic approval.
5. With explicit approval for the chosen scope, set `DNL Status: promoting` to reduce duplicate work.
6. Promote only what is verified against current source, runtime behavior, or current DNL.
7. Keep main README/portal documents focused on current truth and next routes.
8. Move background, historical drift, and working-vs-current comparison into load-on-demand docs when needed.
9. Rewire parent README, maps, guides, and cross-links to point at the new canonical DNL.
10. Check whole-bundle completion separately before considering `@working-to-archive.md`.

If the task is only creating, registering, or editing a working bundle, use `@working-authoring-rule.md` instead of this promotion checklist.

## When to promote a bundle

Treat a working bundle as a DNL promotion candidate when:

1. `DNL Status` is `ready` or an authorized immediate start applies
2. the material is useful beyond one conversation or one person
3. another agent or teammate can reuse it
4. it can become a rule, guide, portal, map, glossary entry, or runbook
5. it is worth maintaining as current knowledge

## When not to promote a bundle yet

Do not promote when:

- `DNL Status` is still `not-ready`
- the material is still mostly exploration notes
- the useful scope is too local or temporary
- the correct DNL layer is unclear
- another worker already has the bundle in `promoting`
- the current source or current docs have not been checked

## Bundle promotion process

### 1. Check and lock the status

- Check Promotion Notes for reservations or interrupted edits. Resolve conflicts before proceeding.
- If status is `not-ready`, stop bundle promotion. Only an explicitly authorized immediate start under `@working-authoring-rule.md` may skip `ready` and enter `promoting` directly.
- With approval, change `ready` to `promoting` before editing canonical DNL.
- If status is already `promoting`, identify the current promoter.
- If status is `promoted` or `closed-no-change`, do not promote again. Check only for missing routes or stale references.

WHY: `working/` can be shared by several humans and agents. A tiny status signal prevents duplicate promotion and half-applied route changes.

### 2. Classify the material

Decide what the reusable part is:

- rule
- playbook
- portal
- glossary
- map
- runbook
- project-specific guide

The document role determines where the promoted DNL should live.

### 3. Choose the DNL layer

Use the smallest layer that owns the rule:

- System layer
  - DNL operating rules, authoring rules, workflow, templates, boundaries
- Shared or company/team layer
  - terms, maps, conventions, or routes that apply across several projects
- Product or domain layer
  - knowledge shared by a product family or domain area
- Project layer
  - implementation-facing knowledge for one source repository or deployable unit

If layers conflict, follow `@multi-dnl-authority.md`.

### 4. Verify before extraction

`working/` was written during work. It may be stale.

Before writing canonical DNL:

- inspect current source code, current runtime behavior, current docs, or other authoritative evidence
- preserve only verified knowledge as current truth
- mark gaps or background differences separately

Do not copy:

- conversational phrasing
- personal context
- stale TODOs
- every failed attempt
- unverified claims

Extract:

- reusable decisions
- current rules
- stable routes
- terminology
- source boundaries
- repeatable investigation paths

### 5. Write canonical DNL

Canonical DNL documents should follow authoring rules:

- README files stay light and route to the next useful documents.
- YAML frontmatter declares `name`, `status`, and `tags`.
- Follow `@yaml-frontmatter-rule.md` for document trust. Neither review nor promotion grants `active`.
- Navigation uses YAML `paths` plus `@tokens`.
- Local Markdown file links are not used in canonical DNL documents.
- Background and decision details are split only when they are substantial enough to read on demand.

### 6. Rewire references

Promotion is incomplete until active routes point to the new canonical document.

Check:

- parent README files
- maps
- runbooks
- guides
- AGENTS.md routing if the entrypoint changed
- workflow references
- any old text that still treats `working/` as current truth

Do not archive the raw bundle before this rewiring is done.

### 7. Finish the status

A partial correction settles only the named claims. Record what changed,
where and at which revision. Keep open claims visible. While work continues
keep `promoting`, then hand off as `ready` or return to `not-ready` with approval.
For an ordinary recurring batch use the cursor and batch log rules in
`@working-authoring-rule.md`, even when no new claims appear.

Before closing, require explicit owner approval, review of the entire scope,
no unresolved holds or pending changes, and no active dependency on raw notes.
Check the index, parent routes and references even for no-change closure.
For recurring work also require explicit retirement of the mission.

- Use `promoted` when at least one canonical change was applied and all
  required changes (including earlier partial work) and route checks are complete.
- Use `closed-no-change` directly from review when every claim is accounted
  for by `COVERED`, `OBSOLETE` or `NO-VALUE` and the bundle required no edits
  to canonical DNL over its lifetime. An empty diff alone proves nothing.

Record the outcome per `@working-authoring-rule.md`, update the active index
within the approved scope and obtain separate approval for any archive move.

## Good promotion result

A good promotion means:

- future agents do not need to read the raw working bundle by default
- current routes lead to canonical DNL
- the promoted knowledge is understandable without the original conversation
- old working paths are not presented as current truth
- the raw bundle can be archived without breaking active navigation

## Bundle promotion checklist

- Was the handoff or permitted immediate start confirmed?
- Was it marked `promoting` while promotion was active?
- Is the promoted content reusable beyond one task?
- Is the target layer clear?
- Does the promoted document avoid contradicting higher-level DNL?
- Was current evidence checked?
- Did the author avoid copying raw working text verbatim?
- Are README/portal documents still light?
- Are parent routes rewired?
- Is the raw bundle no longer needed as a default starting point?
- Does the approved status reflect the whole scope and any remaining work?

## One-line summary

Promotion is the act of turning reusable source material into maintained DNL, then rewiring routes so the raw bundle can leave the active path.
