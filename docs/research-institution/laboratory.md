# Laboratory capability specification v1 proposal

A laboratory is a registered capability. A reviewed local manifest can
reference an approved callable or sandbox image. The registry admits an
exact manifest digest only after checking the same policy and assignment
bindings used elsewhere in War Room.

| Required manifest field | Meaning |
| --- | --- |
| `protocol_version`, `capability_id`, `capability_revision`, `owner`, `operations` | Version, capability ID and revision, accountable maintainer, unique typed operation IDs |
| `input_schema_ref`, `datasets`, `methods` | Per-operation schema digests, required input roles with access and temporal constraints, approved protocol templates and falsifiers |
| `instrument_ref`, `dependencies`, `licenses` | Entry point or immutable image, executable and lock digests, software and data terms including rights for derived artifacts |
| `resources`, `restrictions` | CPU, memory, storage, runtime and spending ceilings, classification, filesystem and egress, credentials and allowed output destinations |
| `output_schema_ref`, `verification`, `limitations` | Output media types and digests, verification and reproducibility tolerances, known validity and applicability limits |

The manifest contains its capability ID and revision and excludes its own
digest. The registry computes the digest of the complete canonical manifest
and stores the resulting ID, revision and digest reference separately.
Experiments pin that external reference. A changed manifest requires a new
revision and registry admission.

An experiment commissions one named operation under pinned assignment,
grant, experiment and manifest refs. The gateway intersects all scopes
and reservations before execution. Run inputs as read-only snapshots. Use
one writable bounded work directory, deny network by default and make
timeouts, cancellation and limits observable. Artifact ingestion validates
path, media type, size, content digest and schema before marking candidate
outputs. The invocation never supplies an approval, institutional decision
or promotion event.

Use the existing experiment and execution receipt schemas. Link the exact
manifest revision and input digests, locked environment, command, seeds,
resource usage, dates, return status, fidelity limits and outputs through the
receipt and run manifest. Preserve failure and inconclusive artifacts in the
dossier with permitted access and retention. Gate consequential claims on a
distinct verifier's signed or trusted-ledger verdict against the registered
criteria. The reviewer verifies provenance, instrument fitness, replication
and domain assumptions.

The first proposed operation is `quant.predictive-information.v1`.
Additional laboratories can register energy demand estimation, engineering
simulation, scientific inference, commercial intelligence or software
evaluation operations when a workload needs them. Prove extensibility with
an inert second-domain operation through the same admission and receipt
pipeline. Verify denied unknown operation, altered manifest, incompatible
schema, forbidden egress, exhausted budget, cancellation, invalid artifact,
and producer-as-certifier cases. Record an explicit limited result when
an approved independent reproducibility tolerance cannot be met.
