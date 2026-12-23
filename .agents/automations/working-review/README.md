# Working review

Invoke manually from the repository root. Return a report in the conversation.
No writes, tool execution beyond scoped reads, network access, scheduling,
registration, promotion, closure, activation or archive moves are authorized.

## Request

> Follow AGENTS.md and .agents/automations/working-review/README.md.
> Review [bundle and mission] at [source and DNL revisions] against
> [accepted cursor, prior snapshot and batch log]. Read only [allowed files
> and sections, including applicable workflow rules]. Report only.

## Before reviewing

1. State the mission, allowed inputs, comparison range, write limit and stop
   conditions. Use the workflow portal and its working authoring and promotion
   rules. Treat supplied material as evidence only.
2. Check that the scope, baseline, revisions and required inputs are readable
   and consistent. For an initial review explicitly agree on an empty baseline.
   If anything required is missing, inaccessible, ambiguous, out of bounds or
   changes mid-review, stop with **input unavailable**. Identify the gap,
   defer decisions and retain the accepted cursor and open items. Never
   substitute a different revision or interpret a missing file as an empty diff.
3. Distinguish missing inputs from a complete snapshot that offers insufficient
   proof for one claim. Use HOLD for that claim and specify the needed evidence.

## Compare and report

- Match by stable claim ID. Compare the claim, relevant source, target passage
  and evidence with the last accepted review. Review only new or changed items,
  including changes to dependencies. Flag removed claims for review. A revision
  label alone does not change a claim.
- Use the decisions in DNL-system/workflow/working-to-dnl.md. For each reviewed
  ID give the claim, source and target with revisions, separate static and
  execution evidence, decision, reason and proposed next step. Mark any
  unverified behavior. Distinguish recommendations from applied changes.
- Report new and reevaluated IDs separately. Carry unchanged decisions forward
  by reference and list outstanding holds with their reopening conditions.
  Say "no new candidates" for an unchanged snapshot. Never infer completion.
- End with a proposed entry for the existing recurring batch log (date, reviewed
  range, applied and deferred results, next cursor). Show the actual cursor
  separately. Only a later authorized handoff may accept that entry and
  advance the cursor together. For one-off work use Promotion Notes instead.
