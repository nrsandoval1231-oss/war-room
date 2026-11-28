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
| `python scripts/verify_foundation.py` | 85 local links across 27 Markdown files, 24 requirements and 14 acceptance gates checked. |
| `git diff --cached --check` | Passed on the staged Phase 0 change against the audited starting commit. |

The validators use locally registered schemas and run without network access
after installation. External sources were inspected as recorded in the
[prior-art review](../research/README.md). Fixture acceptance establishes
shape and pinned-link closure. It does not establish genuine evidence,
authenticated execution, semantic policy enforcement or scientific efficacy.

## Hosted CI

Initial hosted jobs were rejected at admission while the repository was private.
After the visibility change, the rerun completed every workflow step on
the synthetic merge revision for PR head
`c789498302272ac8c01325a7a78bddec34fc78d0`.
The ratification workflow now checks out the exact event head and asserts
its SHA before executing the same validation suite. The PR checks retain
the run and step receipts for the final head. [Successful rerun](https://github.com/nrsandoval1231-oss/war-room/actions/runs/46180582985/attempts/2) · [Current PR checks](https://github.com/nrsandoval1231-oss/war-room/pull/1/checks)

## Public-history review

A mirror of the public repository included all advertised branches and
PR refs at scan time. Gitleaks 8.30.1, verified against its release checksum,
reported zero secret matches in the advertised reachable commit patches.
The tracked-path inventory and targeted content review found no credentials,
private research artifacts, customer records, proprietary business data or
internal infrastructure details. Commit-author and committer metadata
contained names and three distinct email addresses outside the GitHub
noreply domain. No addresses are reproduced here. The history was preserved.
This review covers the repository and advertised refs, with no claim about
unadvertised objects, forks or cached copies.
