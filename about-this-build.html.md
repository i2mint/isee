# About this build

This documentation was built on **2026-12-27 17:02 UTC** from commit fa89ace on branch master, for **isee 0.2.85** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | fa89ace213538b1d6ee3ee8d5e0002fa49b50ba4 |
| Branch              | master                                   |
| Tags at this commit | 0.2.85                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/isee           |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/isee                                                                   |
| Run          | 52141660851                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | b5945897cec159bb5432b33b27d1ee524689a0e2 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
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

Latest release: 0.2.85, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/isee && cd isee
git checkout fa89ace213538b1d6ee3ee8d5e0002fa49b50ba4
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
