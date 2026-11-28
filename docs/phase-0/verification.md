# Phase 0 verification report

The commands below cover the immutable design artifacts and synthetic fixture
contracts. Runtime conformance, isolation effectiveness and quality metrics
are Phase 1 or later tests.

```sh
python -m pip install -r requirements-phase0.txt
python contracts/validate.py
python missions/validate.py
python scripts/verify_foundation.py
git diff --check
```

## Local verification receipt

Run on 2026-11-28 with Python 3.12.14 and the pinned
[dependency set](../../requirements-phase0.txt). Installation succeeded in a
fresh local virtual environment and `python -m pip check` passed.

| Check | Observed result |
| --- | --- |
| `python contracts/validate.py` | 26 schemas loaded and meta-validated. 30 positive records accepted, 43 invalid cases rejected and 25 pinned fixture links resolved. |
| `python missions/validate.py` | 2 profile and draft schemas, 8 mode profiles and 8 synthetic drafts validated. |
| `python scripts/verify_foundation.py` | 83 local links across 27 Markdown files, 24 requirements and 12 acceptance gates checked. |
| `git diff --cached --check` | Passed on the staged Phase 0 change against the audited starting commit. |

The validators use locally registered schemas and run without network access
after installation. External sources were inspected as recorded in the
[prior-art review](../research/README.md). Fixture acceptance establishes
shape and pinned-link closure. It does not establish genuine evidence,
authenticated execution, semantic policy enforcement or scientific efficacy.

## Hosted CI

GitHub rejected the push and pull-request jobs before starting any steps.
Its annotation reported failed recent payments or an account spending limit.
The workflow remains available after the account condition is resolved.
The hosted runs provide no test result. The local checks above executed
the same validation scripts. [GitHub Actions run](https://github.com/nrsandoval1231-oss/war-room/actions/runs/46180534866)
