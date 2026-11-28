# Mission state and recovery

This specification owns transition and liveness rules. Consult
[governance](../../governance/README.md) for who can issue grants and
[methodology](../../methodology/README.md) for decisions about research stages.

`state` describes coordination. Only `active` has a current `stage`:
planning, investigating, verifying, deliberating, experimenting, or
synthesizing. Only `terminal` has an `outcome`: completed,
completed_with_limitations, failed, cancelled, budget_exhausted, or timed_out.
A block retains a checkpoint and intended resume state. Investigators may
work in parallel within an active stage. Each work item records its own
progress independently of the mission's current stage.

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> awaiting_authorization
    awaiting_authorization --> draft
    awaiting_authorization --> authorized
    authorized --> queued
    queued --> active
    queued --> blocked
    active --> active
    active --> blocked
    active --> awaiting_decision
    active --> terminal
    blocked --> queued
    blocked --> awaiting_decision
    awaiting_decision --> blocked
    awaiting_decision --> queued
    awaiting_decision --> terminal
    terminal --> [*]
```

Every nonterminal state can also terminate under the conditions in the table.
Drafts are passive and cannot dispatch. A configured stale-draft deadline
archives them as cancelled. Queued and authorized states are subject to their
admission deadlines, even when no worker ever claims the mission.

A grant pins the immutable submission revision in `awaiting_authorization`.
Operational revisions carry a reference to that proposal through their grants.
A separate state sequence and lease epoch order execution. Verify that
operational scope derives from the approved proposal. Within-scope plan
adjustments and updated budget settlement do not change the approval target.
A material change to approved scope, including purpose, limits or recipient,
requires a newly authorized linked successor. Retain original accounting and
settle outstanding intents against the original mission.

| From → to | Actor | Preconditions and audit effect |
| --- | --- | --- |
| draft → awaiting_authorization | Chief of Staff | Pin objective, mode, proposal, decision requirement, budget and authorization response deadline. |
| awaiting_authorization → draft | Chief of Staff | Revision required. Record returned proposal and reason. Any later submission starts a fresh approval request. |
| awaiting_authorization → authorized | Policy service | Verify authenticated human grant against exact scope and current policy. Persist the grant and expiry. |
| authorized → queued | Orchestrator | Valid grant, matching scope, available budget, pinned mission metadata and feasible deadline. |
| queued → active | Orchestrator | Claim fenced lease and atomically record the transition. Start planning or restore checkpoint. |
| active → active | Orchestrator | Commit stage result and next stage, skipped stage rationale or bounded repeat. Each repeat consumes a pass and has a specific expected information gain. |
| queued, active, awaiting_decision → blocked | Orchestrator or policy service | Record blocker, checkpoint, responsible party, continuation target and deadline. Fence and release any active lease. Deny all research dispatch while blocked. Allow separately authorized, receipt-only reconciliation. |
| blocked → queued, awaiting_decision | Orchestrator | Blocker resolved, approved scope rechecked, deadline and budget remaining. Recover through a fresh lease if queued. |
| active → awaiting_decision | Orchestrator | Seal an immutable reviewed dossier revision, record authorized decision maker and response deadline, release execution lease. The human decision pins that exact seal. |
| awaiting_decision → queued | Orchestrator | Record a request for bounded follow-up within approved scope. Recheck scope and budget. Withdraw the previous seal from current decision use while retaining it for audit. Seal a newly linked revision before requesting a decision again. |
| active or awaiting_decision → terminal | Orchestrator | Complete after dossier seal and any required recorded human decision. If sufficiency falls short, seal internally with explicitly recorded limitations only when the approved scope explicitly allows it and all mandatory gates passed. Missing or false permission excludes this outcome. Preserve eligible partial artifacts under the applicable terminal outcome. |
| any nonterminal → terminal | Policy service or orchestrator | Record mission approval denial, revocation or cancellation as cancelled, irrecoverable failure as failed, exhausted required resource as budget_exhausted, or expired deadline as timed_out. Include trigger and partial artifact manifest when available. |

A dossier seal creates no release authority. Check the named audience, data
policy and grant on every decision submission, export or disclosure.
After termination, use the separate dossier access rule in
[governance](../../governance/README.md#post-close-dossier-access).
An individual action denial is receipted and dispositioned by materiality.
Expiry or revocation of the mission grant stops dispatch immediately.
Mission grant expiry terminates as timed_out and revocation as cancelled.
Expiry or revocation of a supplementary grant denies the covered action and
triggers materiality review for the rest of the mission. Terminal transitions
are immutable. Corrections, recorded decisions received after timeout and
later outcome tracking reference the sealed dossier independently. Restart
after terminal outcome creates a new mission with an explicit predecessor link.

## Execution and failure protocol

Use a transaction with compare-and-swap on expected mission revision and
lease epoch. Every exit from active fences its worker generation. Admit
research actions and commit stage output only with active state and a
current lease, checked against cancellation in the same authority order.
Before sealing a decision dossier, fence additional admissions and settle
required child work. Label remaining uncertain effects if sealing is allowed
by the mission gates. Allocate an event sequence and persist the state and receipt
atomically. Receipts pin actor, inputs, outputs, authorization and policy,
idempotency key, usage and time. Preflight failures are recorded without
dispatch. Never overwrite a failure receipt with a success.

A checkpoint records committed artifact references, work cursor, completed
task keys, attempt counts, outstanding intents and next stage. Persist one
at each stage boundary and before yielding or dispatching leased work.
A logical action is identified by the mission, pinned assignment revision
and durable work-item occurrence within the assignment. For orchestration
work without an assignment, use the mission and a durable control work-item
occurrence in a separate namespace. Pin the operation and normalized input
fingerprint. Retries reuse the idempotency key and receive separate attempt
receipts. Reject reuse of a key for a changed request. Distinct assignments
with identical inputs retain separate execution and independence. Approved
artifact reuse is a separate provenance decision. Reserve worst-case usage and persist the action intent
before calling its adapter. An attempt progresses from reserved intent to pending effect before admission and ends with committed settlement or verified non-delivery. A crash before dispatch and a crash after effect can both leave a pending effect. Absence of a receipt proves neither case. Commit actual usage once on settlement. Keep
reservations for uncertain dispatches until reconciled. A timeout is an
unknown effect unless the adapter or durable receipt proves otherwise.
Retry an unknown operation only with durable deduplication or verified
absence of effect. Otherwise block and request reconciliation.

An authorized operator may pause queued, active or decision-wait work by
requesting a bounded administrative block. The operator may clear that block
only with current permission, within its deadline, and after required
reconciliation.

Pin overall, grant, queue, stage, decision and block deadlines, lease length,
heartbeat interval, retry limit and backoff before work starts. Never renew
an expired lease and never reset the original mission deadline on retry.
Heartbeat records liveness. Only an accepted checkpoint or new durable
progress advances the progress deadline. A watchdog fences an expired or
stalled lease, reconciles pending intents, then resumes or terminates within
the remaining retry, resource and time limits. An unavailable watchdog is an
operational incident. Startup reconciliation runs before dispatch resumes. A stopped offline process makes no liveness guarantee until the next invocation. Status must show overdue or unavailable work and startup must fence overdue work before resuming. Unattended deployments require an independent watchdog.

Retry only transient failures under a capped backoff. Policy denials, invalid
data shape and corrupt artifacts require correction or termination. A timed
wait must have an accountable party and an explicit terminal condition.
Apply a fixed precedence when several terminal triggers occur at the same
transition: cancellation or revocation, deadline or grant expiry, confirmed exhaustion,
then fatal failure. Preserve every observed trigger in receipts.
Cancellation fences leases, disables dispatch, signals child work and
reconciles in-flight operations. Closed missions reject work results as new
research progress. Late settlements can append accounting receipts
without reopening execution. Assign an operator and a reconciliation deadline to unsettled intents. On missed reconciliation deadlines retain the conservative budget charge and transfer ownership to incident handling. Preserve authorized partial results with
missing checks and the classified cause of termination. Expose them
according to the original access rules.
