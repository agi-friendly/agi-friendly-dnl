# Follow a real route: Hankan's original text

> If Hankan skips a URL or a line already in Korean when translating to Korean, does it also disappear from the recognized text you can copy?

You can answer this in your browser. Start with the rule, then follow it into the implementation and a test. You do not need to install Hankan or read the whole repository.

| Stop | What to look for |
| --- | --- |
| [1. Behavior note](https://github.com/agi-friendly/hankan/blob/78136e4a8bbc3dec9a2407ef5de00700102b4b47/docs/M1-verification.md#L5-L7) | The rule: save all recognized source text **before** choosing what to translate. The note is in Korean; the rule is paraphrased here. |
| [2. Implementation](https://github.com/agi-friendly/hankan/blob/78136e4a8bbc3dec9a2407ef5de00700102b4b47/Sources/OverlayLayout.swift#L67-L83) | Find `RecognizedDocument` created before the translation filter. The analysis later returns both that source document and separate translation candidates. |
| [3. Regression test](https://github.com/agi-friendly/hankan/blob/78136e4a8bbc3dec9a2407ef5de00700102b4b47/Tests/HankanTests.swift#L47-L56) | Find the positive assertions for the URL and Korean text in the source document, followed by the negative assertions for the same cases in translation candidates. |

<details>
<summary>Check your answer</summary>

**No.** If Hankan recognizes the text, skipping it for translation does not remove it from the OCR source document. The [user guide](https://github.com/agi-friendly/hankan/blob/78136e4a8bbc3dec9a2407ef5de00700102b4b47/README.md#L21-L25) describes copying the original. The test checks source preservation after OCR, not clipboard behavior or perfect recognition on every image.

</details>

This route is pinned to a public development revision so each reference stays inspectable. It is not a release or performance claim. The DNL pattern is simple: **question → stated behavior → code → test**. Give a new contributor or agent that route instead of asking them to search the entire project.

[Use the fictional login template in your own project](example-route.md) · [Back to the DNL README](../README.md)
