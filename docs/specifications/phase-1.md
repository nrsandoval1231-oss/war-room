# Phase 1 implementation proposal

Start after recorded owner ratification and separate Phase 1 authorization. Deliver a provider-neutral, locally
reproducible read-only research kernel. The first release runs synthetic
missions over a bundled corpus through a deterministic research adapter.
A local human operator approves the mission and optionally records the
decision. Offline evaluation must remain reproducible without credentials.

## Build order and acceptance

| Increment | Implementation | Observable acceptance |
| --- | --- | --- |
| 1. Domain | Load versioned contracts, policy snapshot, mode profile, and local artifacts. Implement typed revision lookup and semantic validation. | Reject malformed, unresolved, misclassified, superseded-for-use and unauthorized inputs at their defined boundaries. |
| 2. Ledger and policy | Implement transactional mission, grant, budget and append-only receipt storage. Implement trusted local identity, fail-closed authorization and atomic resource reservation. | Concurrent requests cannot overspend. Stale grants, forged principals and out-of-scope operations are denied before dispatch. |
| 3. Worker | Implement a local single-worker loop with durable leases, fencing, deadline and recovery rules. Read approved bundled fixture artifacts through an allowlist. | A process crash at each persisted boundary recovers deterministically or reaches a bounded terminal result. Duplicate work is fenced or reconciled. |
| 4. Research path | Execute a Recon profile through deterministic candidate import, institutional verification, limited synthesis, decision recording and dossier export. | A complete dossier and a limited dossier replay without live dependencies. Every consequential recommendation can be walked back to captured evidence and any open challenge. |
| 5. Evaluation and operations | Run the [Phase 1 gates](../../evaluations/README.md), retain redacted receipts, and document startup, pause, cancel, resume, export and restore procedures. | Acceptance checks pass with evidence and no unresolved release-critical defect. Report unexercised behaviors and observed failures. |

## Interface commitments

Provide an offline entry point with submit, grant, run, status, pause, resume, cancel,
decide and export operations. Input is a mission proposal or immutable record,
as appropriate. Output is an accepted revision and receipt or a typed
validation, policy, resource or operational failure. Exit success only
after the relevant durable transaction. The internal ports are clock,
identity, policy, artifact store, transactional ledger and research adapter. Use deterministic test doubles
at each port. The [research adapter proposal](../research-institution/argus-adapter.md)
defines operation mapping and conformance cases. Phase 1 implements a
fixture-backed adapter with scripted results, metering and errors. Run
the same import checks for full, limited, failed and invalid results.
Record each durable intent and reconcile ambiguous results against the
same work-item key. Keep remote transport and laboratory execution gated.

Store records outside Git in a user-selected private directory. One local
transactional database with content-addressed local artifacts is a proposed
default. Independent restart and backup tests must demonstrate consistency.
Validate authorization, classification and limits at each action, including
actions from follow-up assignments. A human decision is its own record.
Expose authorized dossier state, terminal outcome, budget and scope in status
and export. Implement the separate post-close dossier access rule using the
trusted local grant ledger, with audited read-only export and no research lease.

## Engineering standards

Keep state transitions and policy decisions deterministic where practical.
Use dependency inversion around external systems. Exercise normal entry
points and recovery paths in automated tests, including malformed input,
duplicate processing, ambiguous receipts and denied disclosure. Make logs
structured, access-controlled and correlated to receipts with redacted
sensitive payloads. Document assumptions, compatibility changes and migrations.
Use additive compatibility only where existing schema readers support it.
Investigate and optimize CI if it exceeds 20 minutes while preserving
meaningful validation.

Model-provider live calls, general internet access, paid workloads, experiment
execution, persistent memory, external integrations, distributed services and
UI are deferred. Phase 1 evaluates conformance and reproducibility. Claims
about intelligence quality require comparative evidence under the evaluation
framework.

## Trusted local scope profile

The proposal digest covers the exact bytes of its UTF-8 JSON scope manifest.
Reject duplicate keys, unknown fields, non-finite numbers and unsupported
manifest versions. All fields below are required. Arrays contain unique
strings, and an empty array allows nothing.

| Field | Type and meaning for the local kernel |
| --- | --- |
| `version` | Integer equal to 1 |
| `allow_completed_with_limitations` | Boolean. True permits the limited outcome only when required gates still pass. Missing or false permission cannot produce that outcome. |
| `actions`, `resources`, `destinations`, `compartments` | Arrays of exact registered opaque IDs. Wildcards and inferred permissions are disallowed. The local destination registry has no external destinations. |
| `classifications` | Array drawn from public, internal, confidential, restricted. Apply mandatory steward gates independently. |
| `queue_ms`, `stage_ms`, `decision_ms`, `block_ms`, `progress_ms`, `lease_ms`, `heartbeat_ms` | Positive integer duration ceilings in milliseconds. Heartbeat is shorter than the lease. Apply the earlier governing deadline in every combination. |
| `attempt_limit`, `concurrent_lease_limit`, `max_stage_passes`, `retry_backoff_ms` | Positive integer operating caps. The first kernel limits concurrency to one worker lease. |

The mission proposal directly pins the budget, catalog, scope manifest,
objective revisions and decision authority. Objectives carry intended use,
acceptance criteria and evidence thresholds. The pinned policy supplies risk
and approval gates. Plan inputs remain confined to the approved resources.
The proposal deadline, mode wall limit, scope timing controls and dossier
access policy govern closure and partial results. Accept grants through a local
operator channel authenticated by the host account and trusted ledger.
Restrict grant writes to that channel and verify trusted ledger origin.
A fixture or imported JSON file has no such origin. Signed cross-process or
remote grants need a separate protocol and are outside Phase 1.
The policy service stores a typed assignment narrowing keyed by assignment
ID and revision. It uses the same allowlist fields as the scope manifest
and pins the underlying scope, lease, deadline and resource cap.
Intersect proposal, applicable role grants, assignment, current policy and
budget on each action. Treat work-request prose as untrusted data.
