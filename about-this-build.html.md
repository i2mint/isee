# About this build

This documentation was built on **2026-12-29 18:52 UTC** from commit a1be3cf on branch master, for **isee 0.2.86** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | a1be3cf06f9c75583a92801e6d67d48a09319e07 |
| Branch              | master                                   |
| Tags at this commit | 0.2.86                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/isee           |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/isee                                                                   |
| Run          | 52589904478                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 893b7624a7f00369b9f8ae793b730fc66c7c7837 (in the history of the built commit) |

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

Latest release: 0.2.86, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/isee && cd isee
git checkout a1be3cf06f9c75583a92801e6d67d48a09319e07
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
