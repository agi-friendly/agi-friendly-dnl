---
name: "Before answering:"
paths:
  "@config": "{@dnl-root}/dnl-config.toml"
  "@dnl-system.md": "{@dnl-root}/DNL-system/README.md"
  "@ai-context-loading.md": "{@dnl-root}/DNL-system/ai/context-loading.md"
  "@ai-doc-selection-rules.md": "{@dnl-root}/DNL-system/ai/doc-selection-rules.md"
  "@ai-local-context.md": "{@dnl-root}/DNL-system/ai/local-context/README.md"
  "@paths-json.md": "{@dnl-root}/DNL-system/ai/local-context/paths-json.md"
  "@current-user-md.md": "{@dnl-root}/DNL-system/ai/local-context/current-user-md.md"
  "@agi-friendly.md": "{@DNL-agi-friendly}/README.md"
  "@contributing.md": "{@DNL-agi-friendly}/contributing/README.md"
  "@products.md": "{@DNL-agi-friendly}/products/README.md"
  "@dnl-example.md": "{@dnl-root}/DNL-example/README.md"
  "@skills-readme.md": "{@dnl-root}/.agents/skills/README.md"
  "@multi-agent-skill-guide.md": "{@dnl-root}/.agents/skills/multi-agent-skill-guide.md"
  "@dnl-tooling.md": "{@dnl-root}/scripts/dnl/README.md"
  "@dnl-query-tool.md": "{@dnl-root}/scripts/dnl/query.md"
  "@dnl-tree-tool.md": "{@dnl-root}/scripts/dnl/tree.md"
  "@dnl-qa-tool.md": "{@dnl-root}/scripts/dnl/qa.md"
  "@dnl-util-tool.md": "{@dnl-root}/scripts/dnl/dnl_util.md"
  "@public-boundaries.md": "{@dnl-root}/DNL-system/boundaries/forbidden-actions.md"
  "@upstream-updates.md": "{@dnl-root}/docs/upstream-updates.md"
---

# AI entrypoint
- Treat this file as the AI entrypoint for the repository.
- Read and follow `@dnl-system.md` as the system portal.
- Use `@ai-context-loading.md` and `@ai-doc-selection-rules.md` to select the next route by task and subject. Load only the relevant branch.
- Resolve a document alias in its own YAML `paths`. Look up internal roots in `[paths.internal]` of `@config`, relative to this repository. Reading DNL needs no local path map.
- Use `@ai-local-context.md` for an external source checkout or current-user handoff.
- `@paths-json.md` and `@current-user-md.md` if the task depends on local context details.
- If the task mentions a skill, use `.agents/skills/{skill}/SKILL.md` as the source of truth.
- Read `@skills-readme.md` and `@multi-agent-skill-guide.md` only when you need the shared skill catalog or wrapper-maintenance rules.
- Use `@dnl-tooling.md` as the portal for the official tree, query, QA, and maintenance executables under `scripts/dnl`.
- Generated tag/link indexes and QA reports remain ignored runtime artifacts under `.agents/skills`; runtime state does not define source ownership.
- If indexes are missing or stale, rebuild them with `scripts/dnl/dnl_util.py`; do not commit generated index files.
- Before recording or sharing material in a public repository, apply `@public-boundaries.md`, including on draft branches.
- For starter updates, check ownership and rehearse the merge using `@upstream-updates.md`.

---

## AGI-Friendly workspace routes
- Treat this repository as the public AGI-Friendly workspace. For actual brand or product work, enter via `@agi-friendly.md` or `@products.md` before searching project files. The generic starter example is not project policy.
- Before editing a product repository, follow `@contributing.md`, the relevant product and project routes and the selected checkout’s instructions. If the required DNL is unavailable, limit work to read-only analysis and request access before editing.
- Write public-facing documentation in English unless the user explicitly asks for another language.
- Do not assume any private company or product vocabulary is still valid here.
- Treat `README.md` and `docs/` as reader-facing public documentation. Load them when the task is about public explanation, onboarding, or README/docs content.
- Use `@dnl-example.md` only when the task is about examples, onboarding, or the starter route. Do not treat it as private project knowledge.
- Use `DNL-system/` for AI routing, maintenance rules, workflow guidance, templates, or repository-local context.
- When a task depends on repository structure, inspect the current tree or the relevant docs instead of assuming hidden files or legacy path maps.
- Keep changes small, readable, and aligned with the dominant style of the file you are editing.
- If you find stale or private-specific examples, report them before widening the scope.
