# Proposed research adapter v1

War Room owns this port. The offline implementation is a deterministic
manifest-backed fixture, with a scripted clock, statuses, source bytes and
typed failure responses. It uses the same validation path as a future
transport implementation. It performs no provider calls, extraction,
generalized search, credential lookup or remote I/O.

## Target live operations and message format

| Operation | Request | Success or explicit outcome |
| --- | --- | --- |
| Submit | Envelope and immutable request below | Accepted remote job ID, echoed request digest, limits and acceptance timestamp, or typed rejection |
| Status | Pinned correlation and remote job ID | Monotonic event cursor, state, reason and metering with known/unknown flag |
| Cancel | Pinned correlation, remote job ID, cancel occurrence key and reason | Cancel requested, cancelled, already terminal or unknown. Continue reconciliation until terminal or deadline. |
| Import | Pinned job ID and terminal result revision or immutable cursor | Manifest and validated receipt, sources, evidence, claims, findings and contradictions. Partial snapshots carry completeness and missing-item details. |

Use UTF-8 JSON, RFC 3339 UTC timestamps and opaque IDs. Strictly validate
required semantics and reject duplicate keys, non-finite numbers,
unsupported major versions and cross-mission or cross-recipient references.
Use the existing integration envelope for sender, audience, message ID,
correlation, expiry, operation and authenticated payload digest. Freeze
canonical JSON serialization (proposed RFC 8785), SHA-256 and the exact
byte/Unicode offset conventions in shared test vectors. Explicit version
negotiation precedes transport activation.

Submit payload fields are `mission_ref`, `assignment_ref`, `objective_refs`,
`authorization_ref`, `work_item_id`, `questions`, `scope`, `budget` and
`deadline`. A ref binds ID, revision and digest. Scope contains approved
actions, provider/source allowlist, permitted resources, classification,
compartment, egress, retention and output rights. Budget pins wall time,
search calls, fetches, source count, model tokens and monetary ceiling
(integer USD micros), with zero permitted to mean disabled. Reject
unsupported controls before dispatch. Record scope enforcement at the
executing boundary, including redirects and retries. Project only permitted
metadata and questions to the remote service.

Persist intent and reserve the budget before send. Namespace
idempotency by issuer, audience, operation and work-item occurrence.
Identical retries return the same job. Changed digest under the same key
is a conflict. Distinct investigator assignments never share a job or
settlement by default. A transport timeout means unknown submission.
Reconcile the same key without reissuing under a new key. Fence local
leases and quarantine late results after expiry or revocation. Preserve
usage and approved partial artifacts. Apply admission, metering and
settlement through the trusted War Room ledger.

States are queued, running, completed, limited, failed, cancelled and
unknown. Include typed reasons for scope, budget, deadline, provider
coverage, partial/missing artifact, unsupported version, conflict, access
denial or internal error. Unknown is an observation with a reconciliation
owner and deadline. A remote completed job with exhausted budget, coverage
gaps or insufficient evidence can yield limited candidates. War Room applies
its own mandatory gates before mission completion.

## Receipt and import validation

The remote receipt binds protocol, authenticated issuer and audience,
operation, original request digest, mission and assignment correlation,
remote job, strategy/release fingerprint, served snapshot cursor, result
and manifest digests, start/end timestamps, actual usage and metering
completeness. Use a signature or verified transport attestation bound to an
immutable response with locally retained authentication evidence. Bind
the trusted local ingestion receipt to the remote receipt digest. Explicitly
identify missing attestations, invalid digests and out-of-scope charges.

Each source includes immutable snapshot hash, acquisition timing, optional
publication timing, rights, origin and derivation. Each excerpt includes
offset space and exact text. Verify hashes, bounds, excerpt equality,
content lineage, claim references and contradiction endpoints inside the
same authorized job. Evidence that cannot be retained with its source bytes
has declared verification limits. Keep supported observations, inference,
uncertainty and unsupported assertions distinct. Quarantine invalid imports.
Valid research artifacts enter as candidates, preserving contrary evidence
and declared gaps. Domain reviewers establish adequacy and entailment.

## Upstream mapping and readiness

Map submit to POST `/v1/jobs`, status to GET `/v1/jobs/{id}`, cancel
to POST `/v1/jobs/{id}/cancel`, and evidence import to job report, sources,
source text, claims, contradictions and paginated events. Provider verification
is auxiliary. Current creation accepts one question, budget and optional
idempotency key. Current source endpoints expose provenance fields. The
upstream API alone does not demonstrate typed institutional scope enforcement,
per-consumer isolation, changed-payload conflicts, native correlation,
atomic immutable export or the authenticated receipt described above.
Send all applicable ceilings explicitly because omitted caps are defaulted
upstream. The inspected ARGUS budget regards a zero cost limit as exhausted
even for free work. Establish a separate enforceable no-paid-provider
scope or reject that mapping. Verify USD unit conversion and cap rounding
down before enabling a transport. Treat
these as builder negotiation items. An approved gateway can supply a missing
mapping only if it can prove equivalent enforcement and correlation.
Submit no live jobs while any required boundary is unsupported.

Use shared contract vectors for successful, limited, failed and cancelled
results, duplicate and conflicting keys, lost submit response and replay,
late delivery, wrong audience/job or scope, invalid hash/offset, mixed
snapshot, unsupported version, missing or excess usage, exhausted budget
and independent work items with identical questions. A live readiness record
requires builder-reviewed schemas, controlled identity and visibility tests,
scope and cap boundary tests, mutually authenticated test endpoint and
observed import and replay receipts. No endpoint or builder acceptance is
claimed in this proposal.

## Canonical handoff artifacts

[Schema](../../contracts/research/v1.schema.json) and
[conformance vectors](../../contracts/research/v1.vectors.json) define the
implemented offline submit and terminal import profile. Live status, cancel,
transport envelope, authoritative metering and authenticated receipts are
extensions to this same interface. Agree shared vectors for those extensions
with the ARGUS maintainer before any live implementation. The fixture receipt
type carries no remote attestation. The offline profile binds mission,
assignment, objective and authorization references by ID, positive revision
and SHA-256. Result references must match the submitted references. Sources
include acquisition time, optional publication time and an ordered list of
parent snapshot digests for derivation. Typed reason codes accompany the
human-readable reason. Live status, cancellation, authenticated receipts and
transport envelopes still require separate qualification.

A source includes an origin URI. For the offline fixture use
`fixture:<mission-id>/<source-id>`, which identifies the source in the pinned
mission proposal. A web source requires its original HTTPS publication URL and
independently verified acquisition evidence before any live import. An opaque
origin label alone is insufficient. The terminal state and reason code must
agree. Completed uses `ok`, cancelled uses `cancelled`, limited uses
`coverage`, `missing_artifact`, `budget` or `deadline`, and failed uses a
documented failure code. Reject contradictory combinations.

The result manifest is the JSON object containing exactly the result's
`sources`, `findings` and `contradictions` arrays, in their original order.
`manifest_sha256` hashes the canonical UTF-8 bytes of that object. It excludes
the digest itself, receipt, state and correlation fields. Source digests hash
the UTF-8 bytes of the exact source text. Reject duplicate source and finding
IDs even when the objects differ. Resolve each finding and contradiction
against the unique IDs within the same result. Schema array uniqueness alone
cannot establish ID uniqueness.

For fixture hashes, serialize JSON values using UTF-8, ASCII keys sorted by
code point, compact separators, literal non-ASCII characters and literal
slashes. Escape quotes, backslashes and control characters using the standard
JSON escapes, with lowercase hex for remaining controls. Do not normalize
Unicode. Accept integers only within the interoperable safe-integer range,
and reject floats, duplicate keys and unpaired surrogates. Character offsets
are zero-based Unicode code-point offsets with exclusive ends. Fixture
timestamps use six fractional digits and a literal Z. Consumers must enable
date-time format validation alongside the schema lexical pattern.

For financial acquisition the ARGUS maintainer should evaluate OpenBB as a
provider extension alongside direct official fetchers. Require provider source
and license identifiers, availability timestamp and precision, vintage and
observation period, and raw response hash. Reject any provider normalization
that drops these fields unless the independent source snapshot can reconstruct
them. The War Room laboratory consumes frozen data artifacts and owns no
financial data retrieval connector.
