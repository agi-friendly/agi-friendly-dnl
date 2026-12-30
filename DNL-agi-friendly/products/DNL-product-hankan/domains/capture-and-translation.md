---
name: "Hankan capture and translation concepts"
status: "draft"
tags: ["guide-dnl", "hankan", "capture", "translation"]
paths:
  "@product.md": "{@DNL-product-hankan}/README.md"
  "@project.md": "{@DNL-hankan}/README.md"
---

# Hankan capture and translation concepts

Capture lets a user select a region, window or monitor, annotate the image
and export it locally. Area translation starts with Apple Vision OCR.

## Can I copy text that was skipped or failed to translate?

**Yes, if OCR returned text.** In the area translation overlay, **Copy source**
uses the recognized text. For example, when translating into Korean, a
recognized URL and a line already in Korean remain in the copy even when
neither goes to the translator.

Skipping language pack preparation, stopping translation or losing the
translation engine leaves that text available. A capture failure, OCR
error or empty recognition can leave nothing to copy.

- Apple is the default first engine. Choosing local AI uses oMLX directly.
  If it fails, switching back to Apple is a user choice.
- A failed local retry on unchanged text keeps existing Apple results.
  Editing the source starts a new document on retry, so old translations
  no longer apply.
- Live mode uses Apple for new paragraphs. Its source follows the displayed
  result as the screen changes.

For the evidence revision, implementation and reproduction steps, open
`@project.md`. Return to `@product.md` for the product scope.
