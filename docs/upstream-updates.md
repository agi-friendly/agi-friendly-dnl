# Ownership and upstream updates

Use a reviewed merge for a workspace that shares Git history with the starter.
It preserves the original commit IDs, the local work and the point where the
two histories met. Git merges the entire tree, including examples and docs.
Use the [copy checklist](#copying-into-an-existing-project) for a ZIP install
or a repository with no common ancestor.

## What travels together

| Paths | Review during an update |
| --- | --- |
| `DNL-system/` | Take shared AI, authoring, workflow, template and boundary rules together. Keep product facts in local routes. Review any local rule exceptions. |
| `scripts/dnl/`, `tests/dnl/`, `tests/__init__.py` | Update the CLIs, guides, config and YAML parsers, command modules, requirements and tests together. The tooling tests also read the skill guides, structure rule, config and `docs/skill-source-migration.md`. |
| `.agents/skills/{dnl-builder,dnl-query,tree}/`, skill catalog and multi-agent guide | Update the starter instructions with the scripts they call. Merge catalog edits and retain additional local skills. |
| `.agents/automations/working-review/README.md` | Keep the manual report instructions with the workflow portal or retarget its link. No scheduler is installed. |
| `.claude/skills/`, `.cursor/rules/`, `.github/copilot-instructions.md` | Optional adapters. Retain local tool policy and check that installed wrappers still reach the canonical skills or root instructions. |
| `AGENTS.md`, `dnl-config.toml` | Merge by field. Retain local instructions, names, routes, tokens, scan limits, profiles and tag requirements. Check new upstream defaults and tooling paths. |
| `README.md`, `docs/`, `LICENSE` | Keep the workspace introduction and local docs. Review incoming guide links and license changes separately. Preserve applicable notices. |
| `DNL-example/` | Starter fixture. Keep it separate from real knowledge. Retarget its consumers before replacing or removing it. |
| Local knowledge roots such as `DNL/`, `DNL-shared/` and `products/` | Workspace-owned. Compare these paths with the pre-merge tree even after an automatic merge. |
| `working/`, `.working-archive/`, `.repo-history/` | Preserve local bundles, catalogs and history. Merge README instructions, guide and templates independently. The workflow still links to `.repo-history/GUIDE.md`. |
| `.gitignore`, `.fdignore`, `.worktreeinclude`, `CURRENT_WORKING/{.gitignore,.fdignore}` | Merge local ignore, discovery and worktree copy rules deliberately. Check what a new checkout can see. |
| `PATHS.json`, `CURRENT_USER*.md`, scratch files in `CURRENT_WORKING/` | Local only. Keep them outside commits. A clean Git status can hide these files. |
| `.agents/skills/dnl-query/{tag-index,link-index}/`, `.agents/skills/dnl-builder/reports/`, local caches and vendor folders | Regenerate locally. Never resolve a merge by committing generated state. |

In a public workspace, record shareable goals, reasons and status even for
private-code or unreleased products. Apply the [public boundaries](../DNL-system/boundaries/forbidden-actions.md#public-repositories)
to every branch and public fork, including working notes and archives.

## Copying into an existing project

1. Copy `DNL-system/`, the manual review guide in `.agents/automations/working-review/`, the starter skills in `.agents/skills/` and `scripts/dnl/`.
   Merge `AGENTS.md`, `dnl-config.toml` and the starter ignore rules into existing files.
   Preserve the ignore files inside the query skill and any local scratch folder.
2. For unchanged routes, keep `docs/`, `.repo-history/GUIDE.md` and `DNL-example/`.
   If space is shared, retarget or remove the corresponding YAML entries **and**
   body references in `AGENTS.md`, `DNL-system/README.md` and `DNL-system/workflow/`.
   Review ordinary Markdown links in retained reader docs separately.
3. When replacing the example, update `scan.include`, `paths.internal`, both
   `profiles.portal` and `profiles.links`, and `tags.required_by_path`. Check the
   new portal and one real query. A missing scan root can silently reduce coverage.
4. Keep a record of the starter revision and local edits. Compare future releases
   against that revision in a separate checkout before applying selected changes.

## Rehearse a shared-history update

Start in a disposable clone of the committed workspace. Use `git remote -v`
to confirm that `origin` is the workspace and verify the starter URL before
fetching. If `upstream` is absent, add it once with
`git remote add upstream https://github.com/agi-friendly/domain-navigation-layer.git`.
Choose a unique review branch. Before running any tools in the clone, inspect
`git status --short --untracked-files=all --ignored`. Keep any local context in
the original checkout and back it up separately before an eventual rollout.
An incoming tracked file can overwrite an ignored file at the same path even
with `--no-overwrite-ignore`. Aborting a merge may then remove that file.

```sh
git fetch upstream refs/heads/main &&
  before=$(git rev-parse HEAD) &&
  incoming=$(git rev-parse FETCH_HEAD) &&
  git merge-base --all "$before" "$incoming" &&
  git rev-list --left-right --count "$before...$incoming"
```

Stop if the fetch fails or the merge base is ambiguous. With no
common ancestor use the copy path. If the right-hand count is zero, upstream
is already in the history. Check for prior reverts before assuming identical content.
Compare `git diff --name-status "$before...$incoming"` and
`git diff --name-status "$incoming...$before"` for file/directory collisions
and same-name local additions before starting a merge.

The following check stops on tracked edits, untracked files or ignored files.
If it stops, use another fresh clone. Avoid cleaning the original workspace.

```sh
(
  set -e
  changes=$(git status --porcelain --untracked-files=all --ignored)
  if [ -n "$changes" ] || [ "$(git rev-parse HEAD)" != "$before" ]; then
    echo "Stop and inspect the checkout before merging." >&2
    exit 1
  fi
  git switch -c review/dnl-update
  git merge --no-ff --no-commit --no-overwrite-ignore "$incoming"
)
git status --short
git ls-files -u
git diff --cached --stat "$before"
```

If a file blocks an incoming directory, inspect both versions. Abort the pending
merge, move the local item to an agreed path on the trial branch, update its
references, commit that change and repeat from a new `before`. Resolve shared
files one field at a time. Stage only reviewed paths. Inspect `git diff --cached "$before"`
and check that `git ls-files -u` is empty before continuing.

## Verify before committing

Use Git and Python 3.9+ at the repository root. Run the suite where the starter
tests are installed. Substitute a real local portal for the example when needed.

```sh
git diff --cached --check
python3 -m unittest discover -s tests/dnl
python3 scripts/dnl/dnl_util.py tag index build
python3 scripts/dnl/dnl_util.py link index build
python3 scripts/dnl/dnl_util.py tag index check
python3 scripts/dnl/dnl_util.py link index check
python3 scripts/dnl/qa.py --profile portal --fail-on all
python3 scripts/dnl/qa.py --profile full --fail-on all
python3 scripts/dnl/qa.py --profile links --fail-on all
python3 scripts/dnl/qa.py --profile health --json-summary
python3 scripts/dnl/query.py unresolved-summary
python3 scripts/dnl/query.py deps --path DNL-example/README.md --format json
git status --short --untracked-files=all
```

Compare the expected roots, document counts and query targets. An index check
verifies freshness. Health counts are advisory. Investigate unresolved paths,
missing tokens, missing or invalid indexes and unexpected changes in unused tokens.
Check `AGENTS.md` separately as it sits outside the default index.

After review, `git commit` completes the trial merge. Verify `git rev-parse HEAD^1 HEAD^2`
prints `before` then `incoming`, and compare local paths with `git diff "$before" HEAD -- <local-paths>`.
Keep publication and promotion separate from the trial.

## Roll back

- During a pending merge, run `git merge --abort` and verify the previous HEAD and working files. Restore any local-only files from their separate backup.
- After a trial commit, the original branch is still available. Leave the trial isolated.
- To reverse an integrated merge with the workspace as first parent, review later edits
  and rehearse `git revert -m 1 <merge-sha>` on a clean branch. For an immediate
  revert, `git diff --exit-code "$before" HEAD` should be empty. Verify ignored files
  separately and rebuild indexes with the restored version.
- A revert keeps the upstream commits in history. To restore that update later,
  review a revert of the revert before merging newer changes.
