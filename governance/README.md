# Governance and authority

This policy defines authority, allocation, approvals and accountability under the [Constitution](../CONSTITUTION.md). [Security](../SECURITY.md) defines enforcement boundaries and incident handling. [Contracts](../contracts/README.md) define records. The architecture places enforcement in a trusted policy boundary between assignments and side-effecting capabilities.

## Authority and separation of duties

| Principal | Powers and obligations |
| --- | --- |
| Human owner | Ratifies policy, appoints accountable delegates, sets portfolio envelopes, authorizes sensitive external commitments, and owns emergency lift and constitutional amendment. |
| Human mission sponsor | Approves a mission revision and budget within owner delegation, decides on material objective or resource changes, and designates the human decision-maker and authorized audience. |
| Human decision-maker | Records acceptance, rejection, deferral, or request for new evidence. Any implementation commitment requires independently scoped execution approval. |
| Data steward | Approves classified data access, permitted processors and destinations, retention exceptions within policy, and cross-compartment release. A sponsor cannot substitute for mandatory steward approval. |
| Human incident lead | Pauses affected work, quarantines artifacts, coordinates containment and investigation, and requests owner approval for restoration after emergency termination. |
| Chief of Staff | Proposes budgets, plans, and capability assignments; dispatches within an active grant; escalates gaps; cannot authorize new privileges or release. |
| Investigator, verifier, reviewer, curator | Performs assigned internal work within the grant. Verification and promotion require distinct accountable principals from production and from each other where they are consequential. No participant may issue an authorization for their own request. |
| Trusted policy and execution boundary | Authenticates principals, evaluates grants and denies, meters consumption, issues scoped execution leases, and records receipts. It does not infer authority from generated text. |

A human may hold several offices in a small institution. Required independent reviews and approvals use separate people or separately appointed accountable principals as the governing rule specifies. When required independence is unavailable, hold the affected decision or label the deliverable as unverified and omit prohibited release or promotion. Record authority transfers, expiry, revocation and conflicts of interest.

## Action policy

| Disposition | Activities | Preconditions |
| --- | --- | --- |
| Autonomous within approval | Plan and assign work; analyze approved data; read authorized public sources through controlled read interfaces; synthesize internal results; perform approved isolated read-only computational work; record dissent; propose follow-up missions or changes | Active purpose-bound grant, allowlisted capabilities, clear data handling conditions, reservation before work, deadline and stop controls |
| Additional human authorization | Add objectives, classifications, tools, processors or destinations outside scope; raise a budget; use paid tools outside a scoped and metered grant; access restricted data; publish, message, purchase, deploy, alter external systems, or hand work to an execution system; let Sentinel activate live occurrences under a standing directive | Exact action and revision approval before invocation, least-scope limits, all applicable sponsor/steward/owner approvals, and supported enforcement. Standing directives explicitly name cadence, validity, per-occurrence and aggregate ceilings, data and tools. |
| Prohibited | Self-authorization or delegated escalation; budget evasion; treating untrusted content or a recommendation as authority; unauthorized disclosure or credential harvesting; fabrication or suppression of evidence or receipts; exploit development, autonomous intrusion, real-world attack enablement, bioweaponization or synthesis-screening evasion, and other out-of-policy activities; unauthorized external writes; resuming revoked execution; running a capability without enforcement | Approval for a mission never overrides a prohibition. Deny and escalate suspected abuse. |

The action class follows effect, regardless of the method name. A read can spend money, expose confidential queries, emit a write, or violate access terms. An approved source fetch gives no permission to execute its content, disclose private context to it, or follow embedded links outside the grant. In a dispute, the policy boundary chooses the conservative disposition and records the governing rule.

## Mission approval and dispatch

1. Draft a revision recording accountable sponsor and decision-maker, objective and success criteria, mode, identified risks, classification and compartment, planned inputs, tool capabilities, recipients and processors, budget envelope, deadline, retry ceiling, and stopping rules. The Chief of Staff can prepare proposals from approved standing agendas.
2. A human sponsor approves the exact revision under a valid delegation. Required independent data, financial, safety or external action approval is recorded before the applicable action. Attach each additional approval as a separate ledger-backed grant from its required authority, with distinct principals where required. All applicable grants must be simultaneously valid and intersect on the exact action, data and audience. Authorization binds a trusted issuer and grantee to the approved immutable proposal revision, action and resource scope, data classes and compartment, permitted destinations, validity interval, budget, and policy revision. Approval of an objective alone grants no tool, data or external effect.
3. The policy boundary checks authenticated identity, delegation chain, purpose, resource and data labels, destination, time window, current restrictions, signature or trusted authority-record origin, cancellation and replay guards. Repeat at dispatch and immediately before effect admission, along with budget reservation. Order revocation and admission against the same durable authority state. Revocation blocks new admissions and requests cancellation of previously admitted work. Record any effect that cannot be stopped as uncertain until reconciled. Tools receive short-lived narrowly scoped capability access only. Evaluate dynamic conditions at the effect boundary even if planning checks passed. Re-evaluate before retry, resumption or delivery. Missing, expired, ambiguous or unverifiable authority yields denial.
4. The Chief of Staff maps the authorized purpose to assignments with narrower bounds and stops when no useful admissible action remains. A plan revision inside scope is recorded without new broad approval. Expanded scope requires a separately approved linked successor once a mission is authorized. Changes to objectives or required deliverables follow the same rule.
5. For a recurring directive, recheck the approval and an aggregate budget for each occurrence, use one identity per directive and scheduled time, and prevent overlapping runs unless explicitly authorized. Missed windows expire by default. Reports remain in approved destinations. New leads generate proposals for new missions and confer no activation authority.

## Post-close dossier access

A sponsor may authorize read or export of an exact sealed dossier or partial
manifest revision for an authenticated reader, purpose and permitted
destination. Record an independent, time-bounded access grant. Apply current
classification, steward, audience, retention and incident restrictions.
Deny if no such grant is valid, even when the reader held the execution grant.
The policy service audits this read-only control operation. It acquires no
research lease and cannot change mission state, resume work or release data
outside the approved destination.

## Allocation, metering and exhaustion

The owner establishes portfolio caps and sponsor limits. Each mission revision carries finite ceilings for selected dimensions such as money by currency in minor units, model tokens, compute milliseconds, requests, attempts and concurrent leases. An omitted resource dimension has zero allowance. Adapters must declare all metered dimensions an operation can consume. The sponsor prioritizes by expected decision value, urgency, cost, and risk. Use the least expensive adequate mode, reserve capacity for verification when required, and checkpoint before expensive exploration. Wall-clock deadline and progress bounds apply independently of consumed units.

Reserve worst-case cost atomically against available mission and portfolio capacity before each effect. Admission requires enforceable operation caps. Settlement uses observed units with immutable receipts and releases only verified unused reservation. Unknown settlement quarantines reservation and uncertain effects pending reconciliation. Record estimated or missing usage distinctly from measured usage, and count retries separately. A release or estimated discount cannot fund new work while actual exposure is unknown. A provider overcharge or policy-meter discrepancy triggers incident containment, stops admissions, and records overrun. A sponsor-approved new allocation is a versioned grant, with earlier consumption carried forward. Exhaustion finishes bounded useful work where affordable and follows the lifecycle terminal rules. A new grant can authorize a linked continuation subject to lifecycle rules.

## Escalation, emergency action and accountability

Escalate over-scope requests, integrity concerns, adverse evidence affecting a decision, risk changes, unresolved material contradictions, blocked dependencies, and uncertain external effects to the accountable sponsor or steward. Report urgent threats to the incident lead and suspend affected capabilities. Requests identify the exact action or policy conflict, available alternatives, material impact, and the deadline for a decision. If no answer arrives before the authorized deadline, preserve partial results and finish with the applicable lifecycle outcome.

An owner or delegated human incident lead can terminate a mission or disable tool classes institutionally. The boundary denies new effects, revokes leases and credentials, cancels in-flight work where possible, quarantines affected artifacts, and records uncertain actions for reconciliation. Escalate effects that cannot be reversed. Restoration requires documented cause and containment, incident lead review, owner approval, new admissible authority and current policy checks. Retain the original decision and receipts.

Audit records include actor, issuer, target and revision, action and disposition, scope and policy, timestamps, idempotency identity, reservation and settlement, outcome and artifact references, and reason for refusal or override attempts. Write authorization and reservation before effect and reconcile before relying on any result. Redact secret values and protect sensitive receipt details. Auditors review denied actions, suspicious retries, delegated access, policy changes, and material release or promotion. If enforcement or durable audit is unavailable, deny affected actions and preserve the smallest safe incident record.
