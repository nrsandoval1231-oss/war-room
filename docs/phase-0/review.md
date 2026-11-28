# Independent foundation review

Six separate reviewer agents inspected repository artifacts. Each was
independent of the authors in its review scope and worked read-only.
The dispositions reflect repairs in this branch. These are document
and contract reviews, with runtime verification deferred to Phase 1.

| Review scope | Findings | Disposition |
| --- | --- | --- |
| Architecture | A1–A5: exact grant revision drift, scope change routing, expiry, blocked-worker fencing and decision seal revisions. A6–A7: pause/resume and transport envelope. | Lifecycle pins the proposal and decision seal, adopts linked successors for material changes, specifies deadlines and blocked dispatch denial, and defines administrative pause. Phase 1 interface and integration contracts specify the corresponding operations. |
| Governance and security | G1–G7: grant binding, seal versus release, draft liveness, action denials, additional approvals, uncalibrated forecasts and human roles. | Exact proposal scope and intersecting ledger-backed approvals, no implied release, affirmative role routing, passive draft expiry, distinct action dispositions and transparent uncalibrated forecasts. |
| Evaluation | EVAL-1–3: incomplete fault gate, empty denominators and weak mandatory reader rubric. | Named subcases cover forged grants, reservation races, ambiguous dispatch and stale or corrupt restore. Separate completeness and limitations, define undefined denominators and add adjudicated independent dossier checks. |
| Operational feasibility | O1–O6: stale restore, ambiguous calls, reserved-capacity liveness, offline watchdog, pause/resume, replay collision domains. | Fence restores and require authoritative reconciliation, record pending effects before admission, assign ownership and deadlines for unknown settlement, define offline vs unattended watchdog behavior and require digest-bound deduplication. |
| Research methodology | M1–M5: sponsor versus decision authority, unavailable adjudicator, immutable mode profile, convergence condition and claim-centered challenges. | Explicit authority routing, unresolved escalation without invented attribution, profile version and digest, independent stopping bounds and a proposal-to-claims protocol. |
| Contracts and domain model | C1–C11: incomplete immutable proposal, dossier seal, fixture state pins, state-only claim revisions, non-finite JSON, metering, transition receipt invariants, fixture verification scope, assignment permission intersection, scope manifest shape and claim identity semantics. | Proposal and dossier bindings are explicit, execution fixtures pin operational snapshots, verification reuse requires exact content, JSON numbers must be finite, transition receipts carry state-consistent values and structural fixture results are scoped. Phase 1 specifies the trusted scope profile and assignment permission intersection. Proposition edits get new IDs and changed evidence gets renewed verification. |

Independent rechecks covered the revised architecture, operational feasibility,
evaluation and memory semantics. The architecture recheck led to explicit
fencing on every exit from active and separate handling of supplementary
grant expiry. The reviewed fixes and contract checks support handoff for
owner review.

## Final ratification audit

A fresh independent auditor inspected the repository at
`c789498302272ac8c01325a7a78bddec34fc78d0` and ran both offline validators.
The audit covered constitutional and authority boundaries, research
independence, evidence and contract integrity, lifecycle, memory,
experiments, security, evaluation and Phase 1 implementation readiness.

| Finding | Consequence | Disposition |
| --- | --- | --- |
| R1. Execution grants could lapse before a reader accessed a terminal dossier. | An implementation could deny all access to partial results or let export bypass expiry. | Require a separate, bounded grant for read-only access to a specific dossier revision. Test both denied and permitted access after closure without reactivating execution. |
| R2. The idempotency key could conflate independent assignments given the same inputs. | Separate investigations could reuse execution, receipts or settlement and lose independence. | Key retries to a durable work-item occurrence within the pinned assignment. Test distinct assignments, exact retry and conflicting key reuse. |
| R3. The Phase 1 scope manifest lacked explicit permission for limited completion. | Implementers would have to infer permission from prose or invent a field. | Require `allow_completed_with_limitations` in the pinned scope and preserve mandatory gates. Test true, false and omitted values. |

The auditor identified no other material blocker in the inspected artifacts.
These repairs specify Phase 1 behavior and tests. They do not execute them.

The independent recheck confirmed all three fixes and their acceptance cases.
The auditor found no remaining material architectural blocker to the scoped
Phase 1 kernel after ratification.
