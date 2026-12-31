---
name: "Hankan screen source navigation"
status: "draft"
tags: ["map-dnl", "hankan", "screen"]
paths:
  "@project.md": "{@DNL-hankan}/README.md"
  "@build-test.md": "{@DNL-hankan}/build-test/README.md"
  "@swift": "{@hankan}/Sources"
  "@docs": "{@hankan}/docs"
---

# Hankan screen source navigation

Use the checkout and evidence scope in `@project.md`.

## Missing original after a skipped line or translation failure

1. **Did OCR produce the line?** `OCRWorker.analyzeOverlay` in
   `@swift/TranslationCore.swift` calls `OverlayLayout.analyze` in
   `@swift/OverlayLayout.swift`. The document collects nonempty recognized
   lines before `isMetadata` screens out URLs and
   `TranslationEligibility.sourceLanguage` in `@swift/TranslationEngine.swift`
   excludes text already in the target language.
2. **Did the overlay receive it?** In `@swift/AppDelegate.swift`,
   `startOverlay` passes `analysis.document.text` to `setSource` before
   checking for eligible paragraphs or starting an engine.
   In `@swift/OverlayResultView.swift`, `copySource` copies that stored
   text. An empty source disables the button.
3. **Did only translation fail?** In `translateAnalysis`, Apple pack
   refusal or preparation failure stops the loop. Other paragraph errors
   can leave completed translations visible. See `@swift/AppleTranslationEngine.swift`
   for pack errors. In `@swift/TranslationEngine.swift`, `TranslationResults`
   accepts only matching versions and prefers a local result over Apple
   per paragraph. Check `retranslate` in `@swift/AppDelegate.swift` if
   the user edited the source before retrying.

For a changing screen, trace the most recent `LiveResult` in
`@swift/LiveTranslation.swift`. Reproduce with `@build-test.md`.

## Other entry points

| Symptom | Start here |
| --- | --- |
| Wrong region or image | Compare `@docs/capture-selection.md` with `@swift/CaptureSelection.swift` and `@swift/ScreenCapture.swift`. |
| Annotation or arrow placement | Follow `@docs/capture-arrow.md` into `@swift/CaptureAnnotation.swift` and `@swift/CaptureMarkup.swift`. |
| Correct text in the wrong place | Compare the geometry in `@swift/OverlayLayout.swift` with `@swift/OverlayRenderer.swift`. |
| Unexpected engine or shortcut | Start in `@swift/SettingsWindow.swift`, then check `@swift/TranslationSettings.swift` or `@swift/GlobalHotKey.swift`. |
