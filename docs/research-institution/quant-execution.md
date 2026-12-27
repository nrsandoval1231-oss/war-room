# Quantitative pilot execution evidence

The local kernel executed
[the distributed-generation proposal](../../missions/examples/quant-pilot.json).
It sealed a limited dossier and recorded a local defer decision. Its seal was
`6cec08767a70708071d27a513ade48954a017c8ca3a735c33cb0d0ef589f0495`.
The separate numerical instrument verified the supplied dossier seal, linked
its artifacts to that digest, and ran a planted-signal and null fixture.
Run this against an export produced using the [offline CLI guide](../../README.md),
substituting the quantitative proposal and its mission ID.

```sh
python -m pip install -r requirements-quant.txt
python -m laboratories.quant --dossier exported-quant-dossier.json --synthetic signal
python -m laboratories.quant --dossier exported-quant-dossier.json --synthetic null
python -m unittest discover -s tests/quant -v
```

The candidate operation uses pinned NumPy 2.3.5 for ridge solves and paired
block bootstrap, reusing its numerical primitives. It uses a fixed penalty
and market-only and trailing-mean baselines. The fixture reserves contain
24 discovery, 24 validation and 48 measurement months with purged split
boundaries. The operational report includes hashes of the dossier, bundle,
protocol and instrument source, package version, raw predictions, seed,
metrics and disposition. Author execution on December 4, 2026 recovered
the planted gas effect (78.2% relative MSE reduction, 61.6% adjusted lower
bound). The null fixture produced no candidate signals. The load family
in the null fixture was negative at the registered minimum effect.
These synthetic results establish computation against planted structure.

The empirical preflight returned exit status 1 and a durable workspace
report with the admission failure. No rights-cleared, delisting-inclusive
point-in-time universe, aligned predictor vintages and independently
reviewed measurement reserve were present. Empirical admission remains
disabled in the runner. A later empirical increment must implement
provenance, rights and panel-construction verification, confirm benchmark
and power, preregister sensitivity tests and obtain independent review.
Liquidity and costs are applicable to a later hypothetical execution
study. This runner carries no brokerage capability. The experiment is
invoked as a separate local command using a sealed dossier export.
The kernel does not yet commission or attest that process through a
durable experimental gateway.

## ATHENA Trading reuse boundary

The inspected Athena Trading implementation already provides ALFRED
vintage validation, stable availability checks and consumed-holdout
admission. Its ALFRED evidence documents fixture coverage without confirmed
live series acquisition. Reuse those controls and dataset envelopes when
coordinating ARGUS acquisition. The sealed AAT evaluator's independent-
episode bootstrap is unsuitable for autocorrelated monthly forecast errors.
Use the paired block procedure for this workload. No ATHENA runtime or
brokerage code is imported.

## RD-Agent implementation spike

Using pinned RD-Agent `484776c211e4fbbeef03e0ec00d6bbee7362a4f4`,
the isolated Python spike executed selected real `Trace` methods with
inert experiment and feedback records. The first slice omitted annotated
class constants and failed initialization. Retaining those declarations
let the trace record three outcomes, preserve a rejected attempt and
two parent edges, and select the latest accepted candidate. The spike
used no model, provider or scenario runtime. Its source and output are
available with the workspace evidence.

`Trace.sync_dag_parent_and_hist` is a candidate for an adapter when iterative
experiment branching is needed. `ExperimentFeedback.from_exception` supplies
a failure translation pattern. `QlibFactorRunner` and `QlibModelRunner` are
candidate instruments for a distinct model-comparison workload. The current
fixture workload needs only ordered immutable receipts. A full RD-Agent
import adds scenario/config/runtime dependencies, and its latest accepted
selector uses scenario feedback. Trial these components in a bounded
future workload with a frozen baseline and independent evaluation.
