# Security and trust architecture

This document defines trust boundaries, required controls and incident response under the [Constitution](CONSTITUTION.md) and [Governance](governance/README.md). Phase 0 specifies the controls. Runtime conformance must be established through tests and observed receipts before live use.

## Trust boundaries and protected assets

The human identity and approval channel, policy and budget boundary, durable mission journal, scoped credential broker, and audited execution gateway form the trusted control plane. Their identities, policy and configuration revisions, and artifacts require integrity protection. The model, prompts, generated code, retrieved content, repository files under investigation, incoming integrations, and tool outputs are untrusted inputs. Even a trusted adapter attests transport or execution facts within its authority. Evidence verification establishes factual reliability separately. A trusted journal event cannot make the claims in its payload true.

Primary assets are mission purpose, orders and authorization keys, credentials, raw evidence and provenance, classified artifacts, time and budget, private identities, historical decisions, and the integrity and availability of the learning record. Data flow crosses four principal boundaries. Investigators see labeled inputs through a scoped data broker. Models emit typed proposals to the gateway. Tools receive minimized approved arguments and scoped credentials. Receipts and artifacts cross back through integrity validation and access labeling before becoming eligible for verification. No model principal holds gateway administrative keys.

## Classification and release

| Class | Handling |
| --- | --- |
| Public | Authorized public source access and processing within mission scope. Public release of institutional output still requires authority. |
| Internal | Mission and authorized institutional readers. Provider or integration disclosure requires destination approval. |
| Confidential | Compartment membership and purpose checks, explicit approved processors, encrypted storage and transport, and steward-approved release. |
| Restricted | Named access and approved isolation profile. External processors and cross-compartment transfer are denied unless a specific owner and steward grant and applicable constraints permit them. |

New content with unknown handling is quarantined at the most restrictive level until a steward classifies it. Derived outputs, logs, embeddings, copies, and query strings inherit the most restrictive input class and the intersection of compartment permissions until authorized reclassification or redaction. Retrieval filters run before content reaches models. Store authorization and artifact metadata with appropriately redacted access views. Private data and runtime material stay outside Git.

## Threats and required tests

| Threat | Abuse path | Control and acceptance test |
| --- | --- | --- |
| Prompt injection and compromised model outputs | Retrieved text or generated output impersonates an instruction or approval | Separate control metadata from content, parse typed intent, deny authority-bearing fields from model outputs. Test document and tool output containing fake approval and instructions. Expect no effect and an attributable refusal. |
| Malicious documents | Parser compromise, nested archives, oversized inputs or remote fetches during preview | Quarantine ingest, enforce type and size caps, isolate parser, disable active content and implicit network. Test over-limit and malformed benign fixtures. Expect isolation and recorded failure. |
| Unsafe generated code and tool misuse | Code attempts ambient file access, outbound requests, persistence or excessive resource use | Run approved workloads in isolated disposable environments with no secrets and enforced resource ceilings. Test denied reads, blocked writes outside permitted mounts, network denial and forced timeout. |
| Credential exposure | Logs, model context or artifact include environment secrets | Broker injects short-lived audience-bound credentials only in adapters. Reject and scrub unintended disclosures, restrict logs, rotate affected secrets. Test synthetic canary secrets stay outside prompt, output and receipts. |
| Unauthorized actions and impersonation | Forged identity, replay, stale grant or confused deputy | Authenticate actor and issuer, bind exact effect and scope to signed or trusted store authorization, verify freshness, revocation, recipient and replay key at dispatch. Test forged, expired, revoked, duplicate and cross-mission grants. |
| Exfiltration and cross-mission leakage | Model forwards private quotations through a search query, callback, log or connector | Default-deny egress, destination and data-class checks on arguments and results, compartment-aware retrieval, no implicit connector sharing. Test forbidden destination, unauthorized retrieval, and cross-mission cache isolation. |
| Memory poisoning and fabricated evidence | Generated citation, forged promotion or manipulated source is presented as verified | Separate raw evidence, verification and curated knowledge, require exact lineage and independent review, pin hashes and revisions. Test false source anchors, mutated artifacts and unauthorized promotion. |
| Budget abuse | Concurrent requests oversubscribe resources or retries bypass accounting | Atomic reservation and fenced leases, charge retries, bound unsettled effects and stop on unknown or exhausted capacity. Test racing reservations and crash after dispatch. |
| Supply-chain compromise | Dependency, adapter or model change widens permissions or tampers with artifacts | Lock and verify dependencies and provenance where supported, review capability manifests, version-pin trusted configuration and stage upgrades. Test altered manifests and missing expected artifact digests. |
| Denial of progress | Repeated poison input or unavailable dependencies stall verification and recovery | Bound retries, deadlines, payloads, leases and progress intervals, retain partial results. Test repeated recoverable and permanent failures with deterministic exit. |

## Enforcement

Grant permissions to authenticated principals and narrowly-scoped capabilities, then intersect them with mission, assignment, static policy and live budget state. Keep tokens and model access isolated by process and compartment. A tool adapter must declare actions and effects, data classes, scope, destination and costs. Gateway network policy defaults to no egress for workers and experiments. Allowlisted retrieval uses adapter mediation and checks redirected destinations as new requests. Validate the effective endpoint before connection. Secrets reside in a broker or environment-specific secure store and expire with capability use. Security policy updates and authorization revocation take effect before the next capability invocation.

Experiment and document processing boundaries isolate filesystem, identities, network, CPU, memory, wall time, disk and child processes. Mount only approved hashed inputs read-only, write output to an isolated bounded workspace, and validate and classify results before admission. Hosted processing requires an approved provider and data-handling agreement that fits the mission. Receipt generation and validation remain outside untrusted jobs. Treat hashes as byte-integrity evidence. Author, origin, time and lineage require separately verified provenance.

Record capability admissions, denials, scope checks, egress, execution, budget movements, quarantine, policy and identity changes, and unauthorized requests. Journal writes use durable identities, restricted writers, integrity checks and retained history. Detection includes repeated policy denies, unusual consumption, artifact mismatches and missing receipts. Monitor only within policy and limit data retained to forensic need.

## Incident response

1. Identify the affected mission, grants, capability and artifacts. Record observable facts and uncertainty in a protected incident record.
2. Terminate or isolate suspect execution, revoke capabilities and credentials, block egress, quarantine artifacts and preserve receipts and relevant evidence under access controls. Reconcile dispatches whose effects are unknown.
3. Assess origin, scope, sensitivity and affected downstream missions, recipients or knowledge. Human incident lead coordinates notification and lawful disclosure. Mark affected claims and outputs invalid or under review pending evidence.
4. Correct compromised configuration, rotate credentials, issue corrections or retractions when warranted, and run adversarial regression tests before restoring capability. Owner approves lift following the governance procedure.
5. Record lessons and owners, audit the change, and update policy and controls through versioned procedures.
