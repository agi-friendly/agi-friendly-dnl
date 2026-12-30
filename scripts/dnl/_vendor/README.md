# Bundled TOML reader

The portable DNL tools use Python's standard-library tomllib on Python 3.11
or later. Python 3.9 and 3.10 instead use the bundled pure-Python reader
without a package installation or a runtime download.

- Upstream: [Tomli](https://github.com/hukkin/tomli), version 2.3.0.
- Release: [PyPI](https://pypi.org/project/tomli/2.3.0/), pure-Python artifact
  `tomli-2.3.0-py3-none-any.whl` (requires Python >=3.8).
- Verified artifact SHA-256:
  `e95b1af3c5b07d9e643909b5abbec77cd9f1217e6d0bca72b0234736b9fb1f1b`.
- MIT license: the original copyright and license are in `tomli/LICENSE`.
- The four Python source files and typing marker are byte-for-byte copies
  from the wheel. No binary extension or installation metadata is included.
- Version 2.3.0 uses TOML 1.0; later 2.4+ releases support TOML 1.1. Review
  upstream security and compatibility updates, and verify the replacement
  artifact before updating this bundled snapshot.
