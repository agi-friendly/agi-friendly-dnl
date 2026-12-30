---
name: "Why the AGI-Friendly catalogue looks this way"
status: "draft"
tags: ["decision", "agi-friendly", "products", "website"]
paths:
  "@product-map.md": "{@DNL-agi-friendly}/products/README.md"
  "@website-product-status.md": "{@DNL-agi-friendly}/operations/DNL-homepage/website-product-status.md"
---

# Why the AGI-Friendly catalogue looks this way

Start with `@product-map.md` for the current products. These decisions explain how to present them. The review conditions below are prompts for a future discussion.

## Should the website get a fifth card?

**Problem.** Historically, the product map included the website because contributors need to know where visitors find our work. Counting the publishing channel as a product would add a card for the catalogue itself.

**Decision.** Keep the website as the publishing and discovery channel, routed separately from the product list. List four products in the [public catalogue](https://agi-friendly.com/#projects) and its [feed](https://agi-friendly.com/projects.json).

**Reason.** A visitor choosing a tool should see what they can use. A contributor finding where to publish a change also needs the channel on the map.

**Revisit if** the website offers a standalone tool with a user goal of its own.

## Why does DNL get the large card?

**Problem.** Four equal introductions leave the visitor to guess where to start exploring how the lab works with agents.

**Decision.** Feature [DNL](https://agi-friendly.com/projects/dnl/) first. Keep Assenger, Hankan and super-git together below it, each with its own destination.

**Reason.** DNL explains how an agent can find both the relevant material and the decision behind it. This workspace is itself a [working example](https://github.com/agi-friendly/agi-friendly-dnl). Card size says nothing about release readiness.

**Revisit if** a different product becomes the clearest introduction to the lab's collaboration process or visitors need another way into the catalogue.

## Can a card change before its feed?

**Problem.** A reader and an agent can disagree about availability if only the visible card gets a new status.

**Decision.** Confirm release evidence first. Within each language, keep the listing, detail page and version 1 feed in agreement. Follow `@website-product-status.md` for the checks.

**Reason.** People and agents use different views of the same catalogue. A preview or development branch alone cannot establish a public release.

**Revisit if** a new feed version introduces a separate release model. Keep the existing contract for readers of version 1.

For a public spot check, compare [Hankan's page](https://agi-friendly.com/projects/hankan/) with the Hankan entry in the [English feed](https://agi-friendly.com/projects.json). Repeat in each language using the runbook.
