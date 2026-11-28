# Experimental research architecture

This document specifies the experimental research protocol. The [domain contracts](../contracts/README.md), [governance](../governance/README.md) and [security architecture](../SECURITY.md) govern records and authority. Experiment execution is a future capability.

## Design and manifest

Use mathematical modeling, numerical simulation, statistical analysis, algorithm comparison, controlled experiments, benchmarking, hypothesis testing or sensitivity analysis only when the result could distinguish plausible alternatives or establish an important bound. The experiment designer locks a versioned manifest before seeing primary outcomes. Its protocol and environment are hash-pinned artifacts attached to the Experiment record. A manifest comprises:

| Part | Required detail |
| --- | --- |
| Question and estimand | Mission and hypothesis versions, null and alternatives, target population and period, primary estimand or metric, practical effect threshold and conditions that would falsify each alternative |
| Methods and controls | Experimental unit and sample or run count justification, comparison groups or baselines, allocation or randomization, blinding when feasible, known confounders, leakage checks, missing data rules, multiple comparison adjustment if applicable and predefined sensitivity ranges |
| Inputs | Exact datasets, checksums and selection rules, provenance and consent or use restrictions, classifications, transformations, parameter values and assumptions. Keep tuning and holdout inputs independently labeled and separated |
| Environment | Versioned script or notebook, interpreter and dependency lock, environment digest, build recipe, relevant hardware and numeric settings, random seeds and determinism limits |
| Analysis and stopping | Primary test, uncertainty interval method, fixed stopping or preregistered sequential rule, exclusions, outlier treatment, failure criteria and reproducibility tolerances |
| Authority and resources | Authorization and budget versions, allowed I/O, wall time, CPU, memory, storage, output bounds and tools. Network and credential access default to denied |
| Output and verification | Receipt and expected output schema, result category, independent replay or cross-check plan and expected artifact provenance |

Hash the locked manifest, including any analysis script, before opening evaluation results. After an amendment, retain the prior version, revision rationale and when results became visible. Treat post-outcome changes as exploratory unless independently tested on new data. Report exclusions, all primary comparisons and negative, failed or inconclusive runs. Compare models and algorithms under equivalent inputs and resource policy. Use sensitivity analysis to show where an effect changes sign, loses practical importance or depends on contested assumptions.

## Execution boundary and receipt

Execution requires an eligible mission, specific authority for code, inputs and resource ceilings, a reviewed manifest and an enforcement boundary outside the researcher. Inspect code and dependencies without execution, stage approved artifacts, isolate the runtime with no ambient secrets and bounded filesystem/process/CPU/memory/storage/network capabilities, and abort on policy or resource violations. Prevent writes to source, review untrusted outputs before exporting, and quarantine contaminated results. Non-computational empirical work has its own explicit authorization, safeguards and data collection policy. Experiments cannot themselves grant access, create external side effects or relax restrictions.

The execution service binds each receipt to the manifest revision, run key, environment and exact input digests. Record start/end time, runner identity, command or entrypoint, status, actual usage, artifact digests, deviations and sanitized diagnostics. Preserve failed receipts. A planned run, textual narrative or model response does not substitute for this record.

## Result validation

Treat recorded values as one of four result kinds.

- **Measured** values are observations on the specified data, software, instrument or environment with an execution or primary evidence trail. State the thing that was measured and any limitations in external validity.
- **Simulated** values arise from a specified runnable model under documented parameters. Report sensitivity and model validation scope. A measured runtime of a simulation is a measured performance observation, while the simulated system outcome remains simulated.
- **Theoretical** values follow from explicit equations, proofs or model assumptions. Validate the derivation and report where assumptions cease to hold.
- **Speculative** values express agent or human conjecture. Preserve as hypotheses or scenario assumptions with provisional status.

The independent verifier checks inputs, code, analysis, units, leakage, exclusions, robustness and uncertainty; compare a fresh replay or independent derivation against preregistered tolerances. A failed tolerance triggers a discrepancy investigation and limits any dependent finding. Capture deviations and reproducibility limits. Escalate if access policy prevents necessary verification. Publish a reviewable package of data references, manifest, script, environment and findings only at the authorized classification level.
