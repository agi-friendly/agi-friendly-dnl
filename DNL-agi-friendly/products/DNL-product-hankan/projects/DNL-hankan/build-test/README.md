---
name: "Hankan build and verification routes"
status: "draft"
tags: ["portal-dnl", "guide-dnl", "hankan"]
paths:
  "@project.md": "{@DNL-hankan}/README.md"
  "@source": "{@hankan}"
---

# Hankan build and verification routes

The source README at [revision 03ba478][readme] describes an Apple Silicon
macOS 15+ development target with Swift and development signing. The
source tree contains Hankan.xcodeproj, Package.swift and build.sh; the
README owns the exact build options. Read it before running any build.
Do not overwrite an existing app or infer permission to install, sign or
distribute software.

Source verification entries include test-clt.sh, test-apple-host.sh,
Tests/HankanTests.swift, Tests/RegressionFixtureTests.swift and
docs/regression-fixtures.md. These are source paths, not passed test
results. The README identifies macOS permissions and native language-pack
dialog verification as separate checks. This DNL intake did not run a
build, test, installer or GUI.

Use the explicitly selected source checkout `@source` and return to
`@project.md` for other navigation.

[readme]: https://github.com/agi-friendly/hankan/blob/03ba478a2ad62b2fc99b493ad056178c279811a1/README.md
