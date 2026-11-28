# ADR 0002 — Make authority and provenance explicit records

Status is proposed for owner ratification.

Enforce a deny-by-default gateway using authenticated grants, budgets and data
classifications. Pin semantic links to immutable record revisions. Retain a
durable sequence of state changes and execution intents. A free-form dossier
would be cheaper to author but could not reliably attest authority, trace a
decision or reconcile an ambiguous action. Typed links and a transactional
ledger introduce maintenance cost. Revisit physical storage after representative
dossier sizes and restore tests are available.

Authority rules live in [governance](../../governance/README.md). Provenance
and reference semantics live in [contracts](../../contracts/README.md).
