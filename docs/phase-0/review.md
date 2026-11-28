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
