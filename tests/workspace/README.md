# AGI-Friendly navigation checks

Run `python3 -m unittest discover -s tests/workspace` from the DNL root.
These checks belong to this workspace. Run the portable starter suite
separately with `python3 -m unittest discover -s tests/dnl`.

The test follows aliases used in the body from the root agent entry.
It checks whether local knowledge pages are reachable without passing
through examples, raw notes or another repository. It also checks each
portal registration, product and project entries, source tokens,
contribution guidance and the direct screen
and verification routes for Hankan and Super Git. It needs no local path
map. It cannot tell which path a reader will choose or prove behavior.

## Test a fresh reader

Give the reader the root agent entry and **one question**. Keep the
expected distinctions out of the prompt. Ask for the documents used,
the answer, its evidence and the first check still needed. Use a fresh
session for the next question.

| Question | What a useful answer distinguishes |
| --- | --- |
| Can I retry a failed operation from Super Git Work History? | The Writer Lab journal, its evidence checks and the separate ordinary app. A recorded attempt does not establish success or grant a retry. |
| How many commits can I pin to a draft? Does the bookmark default change them? | One per action, multiple per draft, the profile limit and independent expiry. |
| If two checkouts point at the same commit, should Combined HEADs show it twice? | One row per source. Distinguish this from a proposed union of branch histories inside one repository. |
| Why is a URL missing from the Hankan translation? Can I copy it? | OCR output, the translation filter and clipboard behavior require different evidence. Find the regression test and its limits. |
| Where do I record my Work History investigation? | This time the action is to register working material. The answer must reach the workflow rules and preserve unresolved questions. |
| Where is the Assenger server implementation? | An unconfirmed boundary cannot supply a source path. Identify what evidence would allow a new project route. |

Record the revision, first wrong turn, missing evidence and any unrelated
pages opened. Recheck the same question after a route change. Keep
structural results and actual reader observations separate.
