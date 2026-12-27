# schema-oracle

[![CI](https://github.com/Senku-exe/schema-oracle/actions/workflows/ci.yml/badge.svg)](https://github.com/Senku-exe/schema-oracle/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8?style=flat-square)](LICENSE)
[![Zero Dependency](https://img.shields.io/badge/Dependencies-Zero-34d399?style=flat-square)](pyproject.toml)

JSON Schema inferrer, breaking-change diff classifier, and deterministic edge-case payload generator for API CI.

Part of the [**Senku.exe**](https://github.com/Senku-exe) open-source scientific & agentic software engineering lab.

## Features

- Infers strict JSON Schemas from real sample objects (nested objects, typed arrays, required keys).
- Diffs two schema versions to classify **breaking** vs. **non-breaking** changes for API CI gates.
- Deterministically generates edge-case/boundary test payloads (empty strings, zero, negatives, missing optionals).

## Quick Start

```bash
git clone https://github.com/Senku-exe/schema-oracle.git
cd schema-oracle
PYTHONPATH=src python -m schema_oracle --help
```

### Example

```bash
PYTHONPATH=src python -m schema_oracle diff v1.json v2.json
```

## Run Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
