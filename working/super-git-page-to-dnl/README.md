# Super Git — Page-to-DNL intake

- Schedule: 2026-12-30 KST
- Type: domain-work
- DNL Status: not-ready
- Product evidence baseline: Super Git main `3753b45f912f2c2c844665be5a64c2f5b3daf2b2`
- DNL baseline: `66885b2bb49ac0bb97801270e987f91f772d3b56`
- Initial scope: source-material registration and eight individually approved claim extractions. The bundle remains open. Documentation commits do not activate claims or authorize product changes or release.

## Purpose

Extract durable product knowledge from the product planning and user review Pages without treating every proposal, older demonstration, or candidate as current functionality. A new AI agent should learn what the product is, how the work surfaces fit together, where the implementation lives, and where it must defer. Git and the public product source remain implementation authorities. Super Git does not require DNL to run.

## Current summary

- Product direction: fast daily Git work for people; later, beginner-friendly workflows; ordinary tasks without an AI account. Support macOS and Windows using a Tauri interface and shared Rust core, retaining explicit platform and role boundaries.
- The main baseline is read-only in ordinary desktop use, with narrow local profile updates and inspection features. The separate synthetic roles do not imply production writes or network operations. AppKit is historical but still present; do not treat its old instructions as Tauri instructions.
- Existing canonical [desktop direction and historical note](../../DNL-agi-friendly/products/DNL-product-super-git/domains/historical-decisions.md) documents the CLI-first decision and earlier desktop goals; preserve those historical reasons. Its old implementation snapshot is not a current capability matrix.
- Product candidate `0c3e1f2` is not part of baseline main (local object and ancestry checked); leave it separate. No inference from a test-only change to product readiness.
- Actual product/runtime verification was not repeated during this intake. Page records of earlier demos, static source, and new proposed work are distinct evidence classes.

## Working material

1. [Product model and durable decisions](product-model.md) — glossary and product intent candidates.
2. [Screen and source navigation](navigation-map.md) — source-anchored route for a new agent, with ordinary vs trial scope.
3. [Claim review and open questions](claim-review.md) — proposed promotion dispositions, page provenance and working-only backlog.
4. [Source documentation inventory](source-inventory.md) — all 71 Markdown files at the reference revision, with suggested owners and review priorities.
5. [Design follow-up](design-follow-up.md) — retention, selected context and switching questions that need separate checks.

## Promotion notes

### Individual claim reservation — 2026-12-30 KST

- Editor: AGI-Friendly coordinating assistant, delegated DNL document reviewer. Owner authorized the eight named claims below, the corresponding target/route edits and record. Coordination confirmed no other DNL editor for this scope.
- Starting status: not-ready; DNL base `66885b2bb49ac0bb97801270e987f91f772d3b56`; product main `3753b45f912f2c2c844665be5a64c2f5b3daf2b2`. Evidence: the named Pages and fixed source, as described in claim-review.md. No runtime re-execution.
- Reservation: SG-P02, P03, P04 corrected direction, P06 policy and static limits, P07 explicit links/Combined only -> `DNL-shared/products/super-git-product-model.md`; P08 read-only map, P09 Mac fallback, P10 capability boundaries -> `DNL-shared/products/super-git-navigation.md`. Route corrections only in the existing `super-git.md` and product `map.md`. Preserve older CLI history. The remaining claims, product execution, joint commits, general family/Windows expansion and screenshots are outside scope.
- State: applied locally; reservation released after the checks below. No commit exists for this application yet. The exact base remains unchanged; the uncommitted documents await independent review.

### Applied scope and evidence

| Claim | Applied draft target and boundary |
| --- | --- |
| SG-P02 | Product model: Product purpose and boundaries (durable intent; not shipped beginner/AI integration claim). |
| SG-P03 | Product model: Concepts and independence (distinct identities and local state). |
| SG-P04 | Product model and entry: corrected Tauri direction; older CLI/AppKit snapshot remains historical. No cross-platform readiness claim. |
| SG-P06 | Product model: Bookmark and draft-reference policy plus the fixed source's narrower behavior. No new runtime assertion. |
| SG-P07 | Product model: explicit Linked Work and bounded Combined HEADs reading. Joint commit remains unapproved and unresolved. |
| SG-P08 | Navigation: exact source anchors and screen-to-source map; no new screenshot, execution or source authority. |
| SG-P09 | Navigation: warning-only macOS Main Once / Main Only scope; no broader family grant. |
| SG-P10 | Navigation: ordinary vs platform-restricted vs separate Practice roles. No ordinary write/network or Windows status expansion. |

Historical route changes at the initial extraction: `DNL-shared/products/super-git.md` then pointed to both
draft leaves; existing product map still points to that entry and its
wording is current. All four canonical documents touched are editorial
draft, not active. The previous 13045eb implementation remains explicitly
historical.

Evidence correction on extraction: the working navigation draft grouped
committed patch saving with ordinary macOS features. The fixed Tauri README
section "Save one committed patch on macOS" explicitly limits both preview
and save to macOS Manager Practice. Both maps now reflect that narrower
scope. The independent review also identified the omitted Work History
route under P08; both maps now identify it as Writer Lab read-only evidence
inspection, not ordinary or a replay/repair action. No actual export or
Work History launch performed.

Checks: Python 3.12 DNL full QA (51 docs, zero findings) and portal QA
(4 docs, zero findings), both exit 0 with fail-on-all. The system Python 3.9
lacks tomllib, so it was not used. Exact product path checks, local token
route checks, private-reference scan, semantic stale search and git diff
--check passed. Product main and DNL HEAD rechecked unchanged. No product
build, runtime test, screenshot or network operation performed.

Still open: P01 covered (preserved); P05 old four-tab/AppKit details obsolete
as current; P11 historical measurements not default knowledge and new
performance assertions held; P12 physical/runtime/profile/IME evidence held.
Any execution expansion, broader family/Windows admission, screenshots,
auth, joint commit or new runtime assertion remains working material.
Bundle status remains **not-ready**. Future application, activation, closure,
archive, commit or push requires its own approval.

Keep the volatile backlog and execution history out of default routes. Do not reorganize scan roots or change generic DNL-system rules.

Do not copy Page URLs, screenshots containing personal or company information, raw chats, credentials, or local machine paths into public history. Page images were not exported; the screen map below is a textual guide grounded in public source and sanitized page design intent, not a new physical GUI verification.

## 2026-12-30 structural candidate — route relocation only

The initial reservation, claim decisions, approval scope and source evidence
above are historical evidence and remain unchanged. Their approved draft
documents are relocated by the owner-approved AGI organization skeleton:

- [Product entry](../../DNL-agi-friendly/products/DNL-product-super-git/README.md)
- [Product model and decisions](../../DNL-agi-friendly/products/DNL-product-super-git/domains/product-model.md)
- [Earlier CLI and desktop decisions](../../DNL-agi-friendly/products/DNL-product-super-git/domains/historical-decisions.md)
- [Source project entry](../../DNL-agi-friendly/products/DNL-product-super-git/projects/DNL-super-git/README.md)
- [Screen and code navigation](../../DNL-agi-friendly/products/DNL-product-super-git/projects/DNL-super-git/screen/navigation.md)

The product catalogue is now [Products](../../DNL-agi-friendly/products/README.md).
This is a relocation of approved draft knowledge, not a new promotion,
activation, runtime test or source update. The original main source
snapshot 3753b45 and the prior independent scope remain the evidence
boundary; 0c3e1f2 is not promoted as main or runtime evidence.
All open claims and this bundle's not-ready status remain unchanged.
