# Ecosystem integration boundaries

Adapters are deferred and optional. These are proposed War Room contracts.
Compatibility with external implementations requires separate verification.
The local mission and dossier flows have no dependency on any integration.

| System | Allowed outbound intent | Valid inbound result | Authority and failure boundary |
| --- | --- | --- | --- |
| ARGUS | Bounded research assignment through the [research adapter](../research-institution/argus-adapter.md) | Candidate evidence, findings, contradictions and execution receipt | Independently operated research execution. Institutional validation and authorization remain local. |
| ATHENA | Approved evidence-backed lesson proposal | Independent comparative evaluation and limitations | Local method or policy changes follow War Room eligibility and human governance. |
| Orloom | Approved handoff for a specific implementation task, bound to the decision, destination, scope, expiry and idempotency key | Acceptance or rejection receipt and eventual execution evidence | Orloom independently authorizes execution. Pending, rejected and ambiguous handoffs leave the recommendation intact. |
| Foxglove | Scoped verification request with an authorized immutable artifact and evaluation criteria | Independent report, reproducible check receipts, findings and coverage limitations | Foxglove has only the artifact access granted for the request. Output enters War Room as evidence pending validation. |
| Monolith | Versioned knowledge export or import with classification, rights, provenance and correction status | Acknowledged version mapping, correction or imported candidate | Import requires quarantine and local eligibility review. A peer correction triggers revalidation of dependents. |
| Nick OS | Approved status summary or response to a scoped coordination request | Proposal, request status or authenticated coordination event | Coordination messages enter as mission proposals unless separately backed by applicable human authority. |

Use [handoff, authorization and receipt records](../../contracts/README.md)
with exact version references and named trust principals. Before dispatch,
verify grant freshness, audience, allowed data, recipient, operation and
budget. Use an authenticated transport and an audience-bound, replay-resistant
message envelope carrying message and correlation IDs, idempotency key, sender, audience,
protocol version, payload digest, send and expiry times, and signature or
transport authentication binding. Return a typed receipt with the same
correlation ID and payload digest. Agree protocol versions and classify unsupported versions
as explicit rejection. Record intent before dispatch. Deduplicate by issuer, recipient, operation and idempotency key. Reject key reuse with a different digest and retain deduplication evidence through the replay window. Require provenance and integrity checks on every
response and reconcile ambiguous dispatches before retrying. A receiver's
acknowledgment is neither approval nor evidence of execution.

The approved content is the minimized classified manifest and its scoped
artifact access, provided to the named recipient only. Revocation stops
future transfer and triggers reconciliation and recipient notification
where authorized. A recommendation alone cannot authorize dispatch or an
implementation. Changes to recipient, content, tool scope or budget require
reassessment at the authorization boundary.
