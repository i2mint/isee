# About this build

This documentation was built on **2026-12-29 19:01 UTC** from commit 8fac430 on branch master, for **isee 0.2.88** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 8fac4305f286da756f8b23a1977ba0dc7202b1be |
| Branch              | master                                   |
| Tags at this commit | 0.2.88                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/isee           |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/isee                                                                   |
| Run          | 52591514634                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | e38e077f359a9607bcbc3ca9642c80d8114ba0a1 (in the history of the built commit) |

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

Latest release: 0.2.88, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/isee && cd isee
git checkout 8fac4305f286da756f8b23a1977ba0dc7202b1be
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
