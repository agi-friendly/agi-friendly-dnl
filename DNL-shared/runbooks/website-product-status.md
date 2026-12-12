---
name: "Update a product's status on the website"
status: "active"
tags: ["runbook-dnl", "agi-friendly", "website", "products"]
paths: {}
---

# Update a product's status on the website

**Question:** Where should we change Hankan's status so that all four human-facing pages and machine-readable feeds agree?

1. Confirm the new status from release evidence. Do not treat a demo, test, or branch as a release.
2. In the authorized website checkout, start with the content editing guide and its product-update section. Find Hankan by its existing key; update its status in the English, Korean, Japanese and Simplified Chinese source copy. Follow the catalogue generator to confirm both readers see the same source. Do not edit generated files, rename the existing key, or change the version-1 feed contract.
3. Run the website's documented checks and production build; compare the Hankan card and its detail page with the same locale's feed. The status strings should match *within* each locale, not be identical across languages. Verify the existing product path still resolves.
4. A source commit or local build does not change the public site. Report preview and production verification separately; keep deployment outside this task unless authorized.

| Locale | Human-facing listing | Version 1 feed |
| --- | --- | --- |
| English | [Home](https://agi-friendly.com/) | [JSON](https://agi-friendly.com/projects.json) |
| Korean | [Home](https://agi-friendly.com/ko/) | [JSON](https://agi-friendly.com/ko/projects.json) |
| Japanese | [Home](https://agi-friendly.com/ja/) | [JSON](https://agi-friendly.com/ja/projects.json) |
| Simplified Chinese | [Home](https://agi-friendly.com/zh/) | [JSON](https://agi-friendly.com/zh/projects.json) |

**Try it without access:** Open any feed, find the Hankan entry, then follow its published `path` from the site origin and check its status. Without authorized site-source access, stop after comparing public evidence and say what you could not verify.
