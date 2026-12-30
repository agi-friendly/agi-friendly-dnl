---
name: "Hankan screen source navigation"
status: "draft"
tags: ["map-dnl", "hankan", "screen"]
paths:
  "@project.md": "{@DNL-hankan}/README.md"
  "@source": "{@hankan}"
---

# Hankan screen source navigation

Use this source map after selecting the exact checkout through
`@project.md`. The public README and source-file names at
[revision 03ba478][source] are the evidence for the routes below. They
identify where to investigate; they are not assertions that a code path
was executed or that a native permission dialog works.

| Question | Source entries relative to the selected Hankan repository |
| --- | --- |
| Capture selection and source image | Sources/CaptureSelection.swift, Sources/ScreenCapture.swift, docs/capture-selection.md |
| Annotation and markup | Sources/CaptureAnnotation.swift, Sources/CaptureMarkup.swift, docs/capture-arrow.md |
| Translation and live update | Sources/TranslationCore.swift, Sources/AppleTranslationEngine.swift, Sources/TranslationEngine.swift, Sources/LiveTranslation.swift |
| Overlay rendering | Sources/OverlayLayout.swift, Sources/OverlayRenderer.swift, Sources/OverlayResultView.swift |
| Settings, hotkeys and app routing | Sources/SettingsWindow.swift, Sources/TranslationSettings.swift, Sources/GlobalHotKey.swift, Sources/AppDelegate.swift |

Open `@source` only after an explicit local binding is available. Verify
the current contents of the relevant file before editing; do not use a
filename alone to conclude a particular behavior is present.

[source]: https://github.com/agi-friendly/hankan/tree/03ba478a2ad62b2fc99b493ad056178c279811a1
