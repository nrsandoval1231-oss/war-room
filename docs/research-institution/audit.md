# War Room institutional audit

## Scope and status

Baseline main is `ebbc5ee53b70bb789b0fbb26e55e2692f9e675dc`.
The tracked tree contains documents, schemas, fixtures and verification tools.
Git advertised main and two retained topic branches. PR #1
(`phase-0/institutional-foundation`, `809c7ce`) merged November 28, 2026.
PR #2 (`docs/cut-agent-restrictions`, `594e8c0`) merged December 3 and
abridged contributor instructions. GitHub listed zero open PRs at inspection.
[PR #1](https://github.com/nrsandoval1231-oss/war-room/pull/1) ·
[PR #2](https://github.com/nrsandoval1231-oss/war-room/pull/2)

| Surface | State and disposition |
| --- | --- |
| Constitution and ADRs | Evidence attribution, independence, dissent, bounded autonomy and human authority are explicit. Preserve all articles and their precedence. |
| Blueprint and roadmap | Proposed one-worker local kernel and staged roadmap. Clarify execution ownership and keep approved experiment pilots behind the existing experimental gate. |
| Foundation evidence | Structural checks observed locally. Historical matrix tracks 24 requirements and 14 gates. Historical reviews and hosted receipts have their own revisions and coverage. [Foundation status](../../FOUNDATION-STATUS.md) |
| Governance and organization | Human grants, steward controls, separation of duties and capability assignments specified. Runtime identity, scope enforcement and independence remain unbuilt. Offices can be assigned roles within a small team. |
| Research methodology and modes | Eight checked profiles and synthetic proposals. Preregistered falsifiers, initial independence, material challenges and explicit stopping rules are specified. Modes are limits and defaults. Stage selection follows the mission's decision risk. |
| Experiments and adversarial research | Experimental records, durable negative results and claim-centered challenge protocols specified. No runtime experiments or deliberation workers. Use one independent check when sufficient and escalate material disagreement. |
| Lifecycle | Proposal pins, independent work-item correlation, bounded states, cancellation, leases, replay and post-close dossier authorization specified. Runtime transitions and budget settlement remain unbuilt. |
| Contracts and intelligence | 26 schemas and pinned fixtures. Shapes and fixture references checked. Authenticity, authorization, evidence entailment, cross-actor independence and promotion eligibility need runtime enforcement. Mission dossier and curated knowledge have distinct custody. |
| Integration architecture | Nick OS, Orloom, Foxglove and Monolith boundaries proposed. Compatibility and delegated access require direct evidence. Add ARGUS and ATHENA through narrow ports. |
| Phase 1 | Ratification and separate owner authorization pending in inspected records. PR merge establishes repository history. Look for an explicit decision with scope before starting implementation. |
| Evaluation | Frozen cases, comparative baselines and independent dossier review defined. Structural evidence only. No claims about comparative intelligence, calibration or scientific validity. |
| Security | Threat model addresses untrusted content, data classes, authorization, tainted imports, egress, budget, recovery and memory poisoning. Effectiveness still needs runtime evidence. |

## Architectural conflicts and consolidation

1. Blueprint investigation and Phase 1 discovery/read interfaces could grow
   into a second provider engine. Consolidate the local fixture behavior
   behind the research port. ARGUS owns general source retrieval and synthesis.
2. Separate coordination titles can be fulfilled by one bounded application
   service while retaining identity distinctions for approvals and independent
   assignments. Keep local transaction, deadline and fencing semantics.
3. Institutional evidence approval and ARGUS provenance checks answer
   different questions. Preserve both. Treat remote assertions about source
   independence as reviewable metadata.
4. Research memory appears at several layers. Keep docket and lineage in
   War Room, execution caches in the producing systems, reviewed knowledge
   in existing custody and ATHENA evaluation reserves under its own controls.
5. Existing local failure and restoration rules apply to the ledger. Remote
   reconciliation and sandboxed experiment workers enter only at the relevant
   gates. A single remote receipt or successful command provides narrow
   evidence about that operation.

## Local evidence

Baseline commands `python contracts/validate.py`, `python missions/validate.py`
and `python scripts/verify_foundation.py` passed. The first reported 26
schemas, 30 valid records, 43 rejected cases and 25 resolved pinned links.
The second validated 2 schemas, 8 profiles and 8 synthetic drafts. The third
checked 85 local links across 27 Markdown files, 24 requirements and 14 gates.
Historical findings and hosted execution are described in the original
[verification record](../phase-0/verification.md) and
[review record](../phase-0/review.md).

The adapter, laboratory, experimental and independent verification gates in
this proposal remain pending. Deployment and endpoint health are unverified.

GitHub's historical rollup shows two successful `verify` jobs on each
merged PR. Foxglove reported neutral on #1 and success on #2. These statuses
apply to those PRs. They establish no Foxglove coverage for the current
proposal or scientific verification.
[PR #1 hosted verify](https://github.com/nrsandoval1231-oss/war-room/actions/runs/46185812467) ·
[PR #2 hosted verify](https://github.com/nrsandoval1231-oss/war-room/actions/runs/47125592793)

The proposal tree passed the same three validators twice on Python 3.12.14
with identical output and Python socket audit events denied. Foundation
verification covered 103 local links across 34 Markdown files after the
proposal additions. The check protects that validator process and is
structural evidence. `python -m pip check` and `git diff --check` passed.
This was author verification. The Constitution and existing foundation
acceptance record have no edits in the proposal.
