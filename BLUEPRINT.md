# War Room canonical blueprint

War Room develops decision-grade intelligence through independent investigation,
evidence verification, falsification, and feedback from observed outcomes. Its
long-term measure is whether the resulting decisions and discoveries improve
under comparable time and cost constraints.

The [Constitution](CONSTITUTION.md) governs this blueprint. The linked
specifications own their respective details. Proposed documents become the
institutional baseline through owner ratification. Capability names describe
institutional duties and can be fulfilled by a human, a model adapter, or a
deterministic process when its qualification and independence rules allow it.

## Institutional boundaries

| Boundary | Owns | Dependencies |
| --- | --- | --- |
| Governance | Delegation, policy versions, spending rules, approvals, revocations | Authenticated human principals and policy snapshots |
| Chief of Staff | Mission intake, plan, team selection, convergence and escalation | Governance grants, mode profile, expertise and independence criteria |
| Orchestrator | Lifecycle, deadlines, budgets, dispatch, checkpointing, receipts | Pure domain rules, transactions, policy enforcement through ports |
| Investigation and verification | Commissioning research, institutional claims, tests, review and evidence eligibility | Versioned ARGUS research adapter, offline fixture adapter, approved laboratory capabilities and independent review |
| Deliberation and synthesis | Material disagreement, follow-up requests, qualified recommendations | Versioned evidence graph and separate researcher and reviewer assignments |
| Knowledge custody | Reviewable promotion, retrieval, corrections, sensitivity and retention | Durable provenance, governance and independent verification |
| Evaluation | Frozen cases, outcome comparison, uncertainty, cost and failure analysis | Redacted reproducible dossier exports and permission to use them |
| Human decision authority | Decisions, grants, scope changes, institutional ratification | Authenticated and auditable interface |

Domain logic depends on contracts and policy inputs. The application layer
coordinates independently of model, clock, storage, execution, identity and
tool adapters. Provider output is an untrusted candidate. Each adapter receives
a bounded request and returns data or a typed failure. Adapters cannot directly
mutate mission state or approve their own requests. The action gateway
mediates every privileged operation, including persistence promotion and handoff.
The [threat model](SECURITY.md) specifies trust transitions and incident controls.

War Room owns research programs, mission authorization, competing hypotheses,
experimental protocols, institutional conclusions and knowledge eligibility.
ARGUS operates independently and owns general discovery, retrieval,
extraction, corroboration and research synthesis. Laboratories supply
registered domain experiments. The application coordinates the institutional
lifecycle using one ledger and bounded work assignments. The
[proposed responsibility matrix](docs/research-institution/architecture.md)
allocates ecosystem duties and review gates.

## Mission and artifact flow

1. Register the objective, decision context, evidence threshold, mode and
   budget. A verified authorization pins the permitted scope before dispatch.
2. Select relevant capabilities and assign independent investigators when
   warranted. Stage the work under bounded checkpoints and policy gates.
3. Record sources and immutable artifact versions. Extract claims with precise
   evidence links. Review provenance and source independence, test material
   hypotheses and track challenges and unresolved contradictions.
4. Synthesize alternatives, assumptions, uncertainties, minority positions and
   recommendations. Preserve the full decision-relevant chain in the dossier.
5. Record the human decision when required. Track predictions and outcomes
   with independent evidence and send eligible findings for separate knowledge
   review. Linked outcome tracking can continue after mission termination under
   a separate authorization and budget.

The [methodology](methodology/README.md) owns research quality and stage
selection. [Mission protocols](missions/README.md) own mode-specific boundaries.
The [state machine](docs/architecture/mission-lifecycle.md) owns transition,
liveness and failure rules. [Organization](organization/README.md) owns
assignments and independence. [Governance](governance/README.md) owns permission.

## Persistence and data ownership

A mission owns its operational dossier. Knowledge custody owns promoted records.
The human authority and authorized decision makers own grants and decision
records. Raw source and dataset retention remains subject to rights,
classification and deletion policy. Models own no authoritative records.
Store immutable revision keys, canonical digests, provenance, policy
versions, budget reservations and settlements, leases, checkpoint references,
idempotency keys and transition receipts durably. Commit state, audit event
and budget changes in one transaction where they form one decision. Persist
external intents before dispatch and reconcile ambiguous outcomes before retry.

Artifact bytes can live outside the ledger. Publish metadata only after verifying
the immutable content digest and durable presence. Recovery must distinguish
missing content, corrupt bytes, denied access and pending reconciliation.
Preserve partial evidence and explicitly classify its completeness. Keep
sensitive artifacts and credentials outside Git. Backups follow the same access,
classification and retention rules. A restore acquires exclusive dispatch control and fences old worker generations. Verify artifact digests and replay authoritative post-snapshot grants, revocations, receipts and exposure before dispatch resumes. If lineage cannot be recovered, keep the restored workspace read-only and retain conservative budget exposure.

The [intelligence model](intelligence/README.md) and [contracts](contracts/README.md)
own record semantics and wire shape. The [integration boundary](docs/architecture/integrations.md)
owns ecosystem exchange.

## Permanent and replaceable choices

Institutional authority, epistemic rules, provenance, recoverability, typed
boundaries and evidence-backed evaluation are permanent commitments subject to
constitutional change. Model providers, hosting, languages, databases, job
schedulers, user interfaces, artifact stores and SDKs are replaceable.
Phase 1 starts with one local worker and a transactional local ledger. Python
and SQLite are proposed defaults with no wire dependency. A graph database,
vector store, cluster, persistent personas, live integrations and command
center are outside the first kernel. Research staff and owner can use the
institution without ecosystem connectivity. The
[research port](docs/research-institution/argus-adapter.md) uses deterministic
local responses from frozen fixtures during Phase 1. Domain instruments enter
through the [laboratory manifest](docs/research-institution/laboratory.md)
at the experiment gate.

## Evolution and verification

The [roadmap](ROADMAP.md) stages capability expansion. The
[Phase 1 specification](docs/specifications/phase-1.md) defines the first
build and its acceptance. [Evaluation](evaluations/README.md) owns the
measurement protocol and baselines. Replace or remove components when
matched-resource trials show weak benefit. Record durable decisions in the
[decision log](docs/decisions/0001-foundation-first.md).

## Repository and runtime placement

| Surface | Contents and ownership |
| --- | --- |
| Top-level institutional documents and `governance/` | Ratified institutional rules, authority, release scope and independent security controls |
| `organization/`, `methodology/`, `missions/` | Capability mandates, research practices, reviewed mode configuration and inert examples |
| `contracts/` and `intelligence/` | Wire schemas and fixtures, semantic rules and curation policy. Any future reviewed knowledge export follows its own access policy. |
| `docs/` and `evaluations/` | Architecture and decision changes, evidence behind the design, handoff criteria, evaluation protocols and review records |
| `scripts/` and CI | Phase 0 verification tooling. Contract tests stay with their fixtures. |
| Future engine, configuration, prompts and infrastructure | Establish separate directories when a phase introduces actual code, checked policy/configuration, versioned prompts or operational infrastructure. Prompts are versioned untrusted inputs and cannot confer authority. |
| Private runtime workspace | Dossiers, receipts, raw artifacts, credentials, restricted knowledge and evaluation corpora are kept in dedicated access-controlled storage outside Git. |

Each linked specification owns a distinct boundary. Changes that cross a
boundary update both documents and applicable contracts or record a
tracked compatibility decision.
