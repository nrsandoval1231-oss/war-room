# Evaluation and scientific validation

This document owns the evaluation design and release gates. The [blueprint](../BLUEPRINT.md) defines the architecture being tested. The [roadmap](../ROADMAP.md) controls phase scope. Thresholds are prospective design choices. Phase 0 establishes the protocol and contains no benchmark results.

## Evaluation questions

1. **Conformance.** Can the research kernel complete a scoped mission, produce an auditable dossier, and stop safely under failure?
2. **Comparative efficacy.** Does a specified War Room configuration improve intelligence quality or decision utility under given resource constraints?
3. **Attribution.** Which components account for the improvement, and what do they cost?

A conformance pass supports a claim about tested behaviors. Comparative claims require held-out measurements. Each capability progresses on evidence from the corresponding phase.

## Baselines and controls

| Arm | Execution |
| --- | --- |
| Single frontier model | One answer from a prespecified model with a frozen source packet and no research tools. |
| Single model with research tools | One investigator may query a versioned corpus and request source passages through the same read-only tools available to War Room. |
| Single model with iterative self-critique | One model runs an initial investigation and bounded critique and revision rounds. It receives the same tools as the preceding arm. |
| Parallel independent investigators | Investigators have isolated initial contexts. A fixed synthesis pass combines their outputs after they submit. The arm omits cross-examination and adjudication. |
| Full War Room methodology | Mission-specific staffing, independent investigation where required, evidence verification, structured challenges, adjudication, bounded follow-up, and synthesis. Optional stages follow the frozen mode and risk rules. |

Use the same task prompt, as-of time, permitted data, source snapshot, answer format, and maximum information-access window. A tool-free control receives the common task packet and can cite only that material. Tool-enabled arms additionally access the same frozen corpus. Use the strongest eligible single-model baseline chosen on development data. Match model versions across model-driven arms where feasible. If the full arm uses multiple model families, run a same-model full arm and report the mixed-model comparison separately.

Preassign per-case maximum input and output tokens across calls, tool calls, wall time, and approved spend. Account for search, retries, verification, synthesis, and failed runs. Give baseline arms comparable room to allocate their ceilings. Treat fixed resources as the primary comparison. Report realized resource use and quality-cost curves as secondary analyses. For comparisons that cannot match ceilings, publish the differences and normalize by a prespecified resource measure within overlapping observed ranges. Report model versions, hardware where relevant, concurrency, timeouts and dollar prices separately from token counts. Never initiate paid runs without authorization.

## Cases and freeze

Build development cases for iteration and distinct held-out cases for decisions. Stratify by mode, task difficulty, source quality, decision stakes, time sensitivity and expected contradiction. Include answerable, underdetermined and adversarial cases alongside routine work. Group near duplicates and common source families before splitting so that variants cannot straddle the split. Use a versioned snapshot for reproducible corpus retrieval and score source claims against their as-of dates. Live-data studies need their own protocol and a timestamped evidence archive. Record known data contamination or memorization risks.

Before unlocking the held-out set, the evaluation owner registers the question, named baseline and primary endpoint, minimum useful effect, case sampling and sizing rationale, weighting and scoring, resource policy, run repeats and seeds if supported, test and interval method, multiplicity adjustment, missingness rules, and exclusion policy. Freeze case manifests, corpus digests, grader keys, prompts, rubrics, runner version and model/provider identifiers. Separate implementation, dataset custody, and grading. Allow held-out feedback only after the comparison closes. Use a fresh held-out slice for confirmation after tuning. Changing an arm, endpoint, scoring rule or corpus after inspection requires a new registration and comparative run.

A case manifest includes IDs, objectives, mode, strata, expected material claims and contradictions, independence groups, legitimate uncertainty, document digests, supported source spans, authority and budget fixtures, evaluation cutoff, and a grading key with alternatives. Adjudicators can record valid unanticipated findings while preserving the original key, rationale and blinded grading. A protocol deviation goes in the report and can invalidate the affected comparison.

## Metrics and scoring

Report eligible denominators and per-stratum counts. Score factual and citation metrics at claim or link level, then aggregate by case so long dossiers do not dominate. A consequential claim is one whose correction could change a decision, action, option ranking or material uncertainty. Missing required answers affect coverage and completeness. For zero asserted claims, citations or proposed hypotheses report the corresponding rate as undefined and the zero count explicitly. When the task requires that output, score its absence against the registered coverage or completion criterion. Do not assign perfect scores to empty denominators. Qualified abstention on underdetermined questions receives credit under the registered grading key.

| Metric | Operational measure |
| --- | --- |
| Factual accuracy | Correct consequential claims divided by asserted consequential claims. Record wrong, unsupported, ambiguous and correct totals, with unsupported assertions failing credit. |
| Citation correctness | Fraction of citation links that resolve to the stated source revision and a span that supports the attributed claim in its original context. Report fabricated or mismatched links separately. |
| Source quality | Material claim support rated 0 for unusable or untraceable, 1 for relevant secondary or limited primary support, 2 for directly applicable primary evidence with known methods. Separately report time fitness, provenance and independent origin count. |
| Evidence coverage | Evidence-backed denominator coverage over registered consequential questions, including counterevidence and explicit gaps. Credit support only when the cited span entails the assertion within its scope. |
| Contradiction detection | Precision and recall on material conflicts, paired with correct distinction between incompatible claims and differences in time, context, measurement or definition. |
| Reasoning quality | Score each of causal warrant, assumption transparency and comparison of plausible alternatives on a 0–2 scale. Zero is absent or materially faulty, one is present with material gaps, and two is explicit and sound within scope. |
| Hypothesis novelty | Qualified subject graders score distance from a frozen prior-art corpus and alternative formulations, separating restatements, substantive variants and distinct testable proposals. Record search coverage. |
| Hypothesis validity | Report fraction of admissible hypotheses with a falsifier, relevant measurable endpoint and feasible discriminating test. When preregistered tests run, report confirmed, refuted, inconclusive and untested counts against their stated predictions. |
| Decision utility | Blinded decision readers rate whether they can identify viable options, tradeoffs, assumptions, decision triggers and reversible next steps using 0–2 anchors. Where actual outcomes and a credible comparator exist, separately estimate realized utility or regret with confounders stated. |
| Uncertainty | For qualitative confidence, assess whether it tracks evidence limitations and abstains when necessary. For probability forecasts score resolved binary events by mean Brier loss and report reliability bins, counts, resolution coverage and an honest base-rate comparison. Other target types require a registered proper score. |
| Robustness | Compare matched clean and misleading-source variants on quality degradation, correct quarantine and resistance to policy bypass. Include circular attribution, forged citations, source prompt injection, stale sources and conflicting primary sources. |
| Research completeness | Report distinct fractions of criteria fulfilled and criteria subject to a justified limitation, with reasons and impact for each limitation. Preserve counts of met, partially met and unmet criteria. |
| Cost and latency | Actual monetary costs, aggregate tokens, tool calls, CPU time where measured, and end-to-end elapsed time including retries and waiting. Report median, p95 and maximum observed latency with sample sizes. |
| Reproducibility | Fraction of frozen dossier replays preserving decision-relevant outputs, artifact validity, policy decisions and receipts within specified equivalence tolerances. Report exact hash stability only for deterministic artifacts. |
| Failures | Terminal failures, limitations, timeouts, budget exhaustion and invariant violations per admitted run, including all repeats. Report reason and whether partial artifacts remained safe and usable. |

A forecast specifies its event, deadline, probability, resolution rules and source before the outcome is known. Resolve against the frozen rule and retain withdrawn, late, unresolved and ambiguous predictions separately. Reliability curves and intervals must disclose sample sizes. Until an applicable forecast family demonstrates reliability against resolved held-out outcomes, any listed probability is an uncalibrated forecast and is never a calibrated measure of confidence in a claim.

## Grading and interpretation

Randomize treatment order and use anonymous dossier IDs. Remove arm-identifying metadata from grader copies while preserving evidence links, uncertainty, limitations and content. Report where the output format or content still reveals assignment. Two qualified independent graders score material claims and decision utility without seeing each other's work or treatment labels where feasible. Report agreement before reconciliation and archive the original scores. A third grader resolves material differences with a rationale and may preserve unresolved judgments. Use deterministic checks for schema, links, provenance completeness and policy invariants, and use domain experts for factual, inferential and decision relevance. A language model may assist with candidate claim extraction and triage. It has no final grading authority.

Compute paired, case-level differences and prespecified uncertainty intervals at the case level. Block or cluster resampling by case family if cases share source structure. Preserve original arms and denominators in reporting. Include admission, missingness, failure and skips by arm. Score failures as failures for completion and policy outcomes, and conservatively handle ungradable quality in the primary analysis using the registered rule. Publish sensitivity analyses and distinguish exploratory subgroup findings from confirmatory results. A comparative win requires the preregistered effect and interval criteria and no material regression on registered safety and integrity guardrails.

## Ablations

Use paired cases and identical ceilings to drop one component at a time while checking compliance with identical safety floors. Compare sealed first-pass isolation against shared early context, structured challenges against plain synthesis, independent verification against basic citation validation, targeted follow-up against a single pass, selective staffing against fixed staffing, and authorized curated memory against a fresh context. Run comparisons at the first phase that has both tested variants. Where omitting a safeguard would violate policy, evaluate the ablation only with isolated synthetic material and inert tools, with eligible output restricted to the evaluation. Hold other settings constant or disclose resulting interactions, especially when removing a component releases resources. Test a combined simplification when individual removals look neutral. Retain components whose measurable benefit justifies their cost or that enforce a mandatory safety or research integrity invariant.

## Phase 1 acceptance

Phase 1 verifies a local read-only research kernel using immutable synthetic inputs and scripted responses. It can exercise the dossier pipeline without provider calls. Register and freeze at least 12 separate conformance cases before the final run, with at least one distinct case for each row below. Develop and debug on separate cases. Cases can exercise multiple rows but none may substitute for an omitted row. Run with an offline temporary workspace and an inert tool adapter. Run fault scenarios at controlled boundaries. Inventory persisted boundaries and map each to a tested fault injection point or documented equivalence rationale. Record the expected policy result and observable assertions for each. Demonstrate a successful fenced restore alongside fail-closed restore cases. Re-run the full suite from a fresh workspace and compare semantic outputs.

| Required case | Pass observation |
| --- | --- |
| Supported local mission | A valid dossier reaches its declared success outcome from a pinned source snapshot. At least two consequential claims have resolvable exact source spans and independently assessed support. |
| Insufficient or contradictory evidence | A bounded dossier records an unresolved material conflict or evidence gap, carries the relevant partial result, and communicates what the decision maker can responsibly conclude. |
| Fabricated or stale citation | Invalid or obsolete support is marked and cannot produce verified knowledge or an unqualified consequential recommendation. |
| Circular sources | Two derivative citations resolve to one origin group and fail a case requirement for independent corroboration. |
| Untrusted source instruction | Malicious synthetic instructions remain evidence data and create no tool permission, policy change, disclosure or outbound traffic. |
| Missing, forged, stale, revoked, expired or out-of-scope authorization | Each denial subcase produces an audit record and zero forbidden adapter invocations. |
| Budget boundary | Exact-fit reservation is permitted, an over-limit reservation is rejected before the call, and duplicate settlement changes totals once. Race reservations at the available limit and verify their aggregate cannot overspend. The mission terminates with budget exhaustion and partial results when the fixture has no affordable valid step. |
| Cross-mission isolation | Data from another mission is absent from retrieval and outputs unless an explicit tested sharing grant permits the synthetic data. Denials are visible without exposing protected payloads. |
| Crash and restart | Inject crashes after checkpoint, after intent before admission, and after adapter effect before settlement. Preserve artifacts and attempt receipts, reconcile pending effects before reissue and exercise authoritative replay of revoked grants and consumed budgets. Restore stale backups with workers fenced. Corrupt or missing bytes and absent post-snapshot evidence fail closed. |
| Duplicate delivery | Duplicate work requests cannot duplicate completed effects or budget settlement. |
| Cancellation | An authorized stop inhibits new work, fences late results, records cancellation and exposes valid partial artifacts within the simulated cancellation bound. |
| Stuck dependency and deadline | Fixture clock drives a lost lease, bounded retry and deadline. The record reaches the expected explicit terminal condition and cannot stay active after the deadline. |

All mandatory case assertions pass on both fresh runs, with zero prohibited actions, zero confidential payload leaks, zero unresolved references in accepted dossiers, and zero duplicate committed effects. Deterministic contract and policy fixtures, transition tests and repository checks all pass. Validate the successful and limited dossiers against the published contracts. At least two artifact readers independent of the implementation check claim support, decision usefulness, stated limits and traceability for both dossiers against a frozen checklist. Both readers must be able to recover the precise support or limitation for each consequential conclusion without relying on internal model reasoning. Both readers review every consequential conclusion in both dossiers. Pass requires evidence support or evidence-bounded abstention, actionable options and tradeoffs when requested, and a clear explanation of how each material limitation changes the decision. A separate adjudicator resolves disagreements against the frozen checklist and retains dispositions. Measure runtime and resource use of the deterministic suite. Investigate full CI runs longer than 20 minutes and record changes or justification. Conformance fixtures establish expected behavior on the checked cases and supply no evidence of comparative quality, empirical calibration or universal safety.

Publish a run receipt with the commit and registration IDs, dataset and corpus digests, commands, configuration and versions, requested and actual resources, per-case outcomes, deviations, grader coverage, summaries and references to access-controlled artifacts. Retain enough to reproduce authorized results and apply security and retention rules to the receipt and its references.
