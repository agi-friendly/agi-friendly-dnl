# Expand the AGI-Friendly DNL as real work needs it

- Recorded: 2026-12-13 KST
- Type: dnl-internal
- DNL Status: not-ready
- Decision: Direction agreed; implementation deferred. This is a working note, not current policy.

## Why

Keep the existing [workspace entry point](../../DNL-agi-friendly/README.md), [product map](../../DNL-agi-friendly/products/README.md), and [first real route](../../DNL-agi-friendly/operations/DNL-homepage/website-product-status.md) useful as products grow. A fresh Codex session already followed the website route to the source and verification steps without prior conversation; that was a read-only trial, not a rollout of the proposed layout.

## When we return to this

- [ ] Add short brand rationale, team roles and decision boundaries, and a local-path guide under the organization knowledge root (earlier layout proposal). Keep the current entry point and routes working.
- [ ] Map only the homepage first. Keep stable, relative repository paths and external logical tokens in tracked `dnl-config.toml`. Publish only an example without real path values if a template is useful. Put actual checkout paths in each machine's ignored `PATHS.json`. Do not put private source, internal links, or credentials in this public repository.
- [ ] Try the route from fresh sessions on M1 and M5, including a separate worktree. At the time of this plan, the CLI classified external tokens without resolving the older local path map. The reviewed upstream update supplies explicit `paths.py` resolution from `PATHS.json`; the proposed fresh-session checkout test remains pending. Confirm the target repository, branch or worktree, and path before changing any files; copying local context to a worktree does not prove it points to the right checkout.
- [ ] Split into `products/DNL-product-*/` only when a product has enough decisions and design material to need its own entry point; DNL is the first candidate. Split website deployment and operations into `operations/DNL-homepage/` only when those procedures need a separate entry point. Update scan roots and QA profiles, regenerate indexes, and recheck old links when either split happens.

Promote the reusable guidance only after the checkout test passes. Keep this note in `working/` until then; do not move folders, change tool behavior, or alter local path mappings just to register the plan.


## 2026-12-30 structural candidate

The owner-approved skeleton uses DNL-agi-friendly for organization knowledge,
products/DNL-product-* for product domains, and projects/DNL-* for confirmed
source projects. The homepage is under operations/DNL-homepage. This local
draft structure supersedes the earlier proposed folder names but does not
authorize homepage source mappings, cross-device verification, deployment
or closure of this working bundle. The remaining planned checks are still
open; DNL Status remains not-ready.
