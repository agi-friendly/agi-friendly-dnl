---
name: "Hankan build and verification routes"
status: "draft"
tags: ["portal-dnl", "guide-dnl", "hankan"]
paths:
  "@project.md": "{@DNL-hankan}/README.md"
  "@source": "{@hankan}"
  "@fixture": "{@hankan}/Tests/Fixtures/TranslationRegression/v1"
  "@screen-map.md": "{@DNL-hankan}/screen/navigation.md"
---

# Hankan build and verification routes

See `@project.md` for the source revision and evidence limits. On Apple
Silicon with macOS 15+ and Swift, follow `@source/README.md` for the
separate `SCREEN_TRANSLATE_PREVIEW` output of `@source/build.sh` or use the
Hankan scheme in `@source/Hankan.xcodeproj`. Keep the installed app intact.
The `HANKAN_TRANSLATION_PREVIEW` demo uses fixed text and translations.
It cannot exercise an actual engine failure.

## Check source retention

For skipped URLs, open `@fixture/images/09_identifiers_only.png` and
compare **Copy source** with the recognized lines. Use
`@fixture/expectations/09_identifiers_only.json` to catch OCR errors.
Run clipboard checks in a disposable test session.

1. For a translation failure, target Korean and open
   `@fixture/images/06_mixed.png` with the image picker. Compare recognition with
   `@fixture/expectations/06_mixed.json`. Record OCR omissions separately.
2. With a needed Apple pack absent, skip its preparation when offered.
   Alternatively, select local AI for the first translation with oMLX
   unavailable. Use **Copy source** and check all recognized lines,
   including Korean.
3. In a separate run, obtain an Apple result and retry with local AI
   unavailable, keeping the source unchanged. Check that the Apple result
   survives. Use `@fixture/scoring.json` for the proposed criteria and
   `@screen-map.md` to locate any loss.

## What the tests cover

From the selected checkout, `@source/test-clt.sh` runs synthetic assertions.
Full Xcode supports XCTest via `swift test --scratch-path build/tests`.
In `@source/Tests/HankanTests.swift`, `testOCRPreservesNonTranslatedSource`
checks that the document contains a URL and Korean text while translation
candidates exclude the URL and Korean-language paragraphs.
`testResultVersionsAndFallback` checks source retention and rejected
retry results. Neither exercises the actual clipboard after an engine
failure.

`@source/Tests/RegressionFixtureTests.swift` checks the fixture data
described in `@source/docs/regression-fixtures.md`. The English-to-Korean
host check in `@source/test-apple-host.sh` skips when the pack is absent.
Record that as skipped. Check native permissions and dialogs separately
using `@source/docs/M1-verification.md`.
