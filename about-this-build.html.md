# About this build

This documentation was built on **2026-12-29 18:58 UTC** from commit 819929b on branch master, for **isee 0.2.87** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 819929ba059761e35dc5a0d5bd788c4689fc2051 |
| Branch              | master                                   |
| Tags at this commit | 0.2.87                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/isee           |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/isee                                                                   |
| Run          | 52590990667                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | ac946de5d919973ae34a791d446d350c5a7a5536 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                           |
|---------------|---------------------------|
| theme         | auto (Sphinx theme furo)  |
| accent        | #006a7b                   |
| api_generator | autosummary               |
| ignore        | tests/, scrap/, examples/ |
| agent_outputs | true                      |
| aggregates    | md                        |
| ai_artifacts  | true                      |

## Package on PyPI

Latest release: 0.2.87, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/isee && cd isee
git checkout 819929ba059761e35dc5a0d5bd788c4689fc2051
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
