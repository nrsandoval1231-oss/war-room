# Offline kernel execution and review

The CLI executed the bundled mission on December 4, 2026 using Python
3.12 and a fresh private SQLite ledger. It retained two separately
correlated runs, one unresolved challenge, a limited outcome and an
attributable local defer decision. The sealed dossier SHA-256 was
`be0cc00d1cd285d2044959eff2ab49cc1cb8734e81191d80ba3610e384ff423c`.
The workspace holds the full export. Producer and fixture-verifier
identities in that export are test principals. The operator identity is
the host UID acting in the local trusted operator role.

Local tests cover proposal/dossier binding, unauthorized admission and
export, completion, limitations, failure, cancellation, expiry, pause,
restart after an intent, concurrent replay, backup readability, budget
limits and prohibited self-certification. Two fresh fixed-clock ledgers
produce the same seal. Real-clock operational receipts include the actual
times, so SHA-256 values differ across live CLI replays.

The implementation scopes dispatch to a bundled-response interpreter and
commits an intent before invocation. SQLite serialization, bounded fixture
inputs and pure replay replace a lease daemon for this workload. No
external dispatch, live worker, unattended expiry watcher, provider
credentials, institutional memory promotion, cross-account role login,
multi-host backup fencing, or live adapter is present. The local profile
keeps its records in SQLite and emits a dossier JSON document. Full
mapping to the Phase 0 wire record collection and semantic gates remains
a review item. SQLite backups in the tests demonstrate readability and
seal preservation, with production recovery and stale-copy fencing
outside that evidence.

The current offline fixture verifier accepts only source URIs scoped to the mission and source ID, acquisition times no later than the receipt, and empty derivation lists. Derived sources and live transports require separate verification.

The fixture integrity verifier checks linkage, digests, excerpt boundaries
and metering. It provides neither empirical adjudication nor independent
acceptance of this implementation. Appoint two independent dossier readers
and an adjudicator per the [evaluation gates](../../evaluations/README.md).
A reviewer should reproduce the commands in the [repository guide](../../README.md),
inspect opposing evidence and try altered receipts, premature decisions,
restored copies and expiry before signing any applicable acceptance record.
