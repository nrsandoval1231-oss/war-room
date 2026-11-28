# Intelligence model

The [Blueprint](../BLUEPRINT.md) owns institutional boundaries. The intelligence model owns the meaning, lineage and review of research records. The [contracts](../contracts/README.md) serialize them. [Institutional memory](memory.md) governs reuse and correction.

| Entity | Definition and required lineage | Accountable producer |
| --- | --- | --- |
| Source | Origin and hash-identified captured material with acquisition time, access basis and upstream origin group. Can derive from other Sources. | Intelligence or authorized acquisition adapter |
| Evidence | Re-locatable extract or output, pinned to Source, acquisition receipt and context with usage limitations. The same Source may contain opposing evidence. | Investigator |
| Observation | Description of a thing recorded, when and under what conditions, with Evidence and method. Scope and instrument limits travel with it. | Observer or investigator |
| Claim | One checkable or evaluable proposition, linked to observations, evidence for and against, validity scope and verification history. Normative claims declare their value basis. Assumptions remain assumptions. | Investigator |
| Verification | Independently attributable attestation of integrity, support, refutation or inconclusiveness for an exact source, evidence, claim or finding revision. Includes method and independence rationale. | Evidence Verification |
| Hypothesis | Proposed explanation or prediction with assumptions, alternatives, falsifier and expected observations. Links to motivating Claims even where the best test is still unknown. | Relevant research division |
| Experiment | Preregistered protocol, hypotheses and pinned inputs, environment, entrypoint, controls, seeds or determinism rationale, approved grant and budget. Actual runs append receipts. | Science / Engineering |
| Finding | Study result with evidence, reviewed claims or experiment and receipts. Labels measured, simulated, theoretical and speculative findings. | Investigator, then verifier |
| Challenge | Specific objection to a Claim naming rationale, material consequence, proposed resolution and available supporting evidence. | Red Team or authorized reviewer |
| Contradiction | Material conflict among scoped claim revisions with evidence, disagreement type and explicit disposition. | Adjudicator |
| Deliberation | Structured review of independent submissions, challenges, counterarguments, resolution and minority reports. | Independent adjudicator |
| Recommendation | Decision option, alternatives and their applicability, reasons linked directly and transitively to claims, findings, supporting and opposing evidence, verification, assumptions, limitations and unresolved contradictions. | Synthesis lead |
| Decision | Attributable human disposition, rationale and conditions for specific reviewed recommendation versions. | Authorized human decision maker |
| Prediction | Falsifiable future event and horizon with frozen resolution rule and assumptions, optional probability and its calibration status. | Forecaster |
| Outcome | Follow-up observation tied to decision or prediction with measurement, resolution status, evidence and caveats, including missing outcomes. | Outcome owner with independent adjudication for scoring |
| Knowledge | Stewarded contextual assertion linked to source claims, verification, open disputes, replacement history, expiry and retention. | Knowledge steward |
| Lesson | Evidence- or outcome-linked proposed process change with scope, owner and follow-up. Lessons carry their own uncertainty and are subject to review. | Mission lead or steward |

Confidence uses ordinal `undetermined` (insufficient basis), `low` (material uncertainty dominates), `medium` (substantial support with decision-relevant gaps) or `high` (convergent independent support with bounded material uncertainty). Record the rationale and what could change the assessment. Confidence varies with evidence quality, provenance, independence, applicability and uncertainty. It is separate from verification status and from consequence severity. A verification verdict applies to an exact reviewed object and scope, so `supported` permits later revision or refutation. Preserve the polarity of evidence links and record contested or indeterminate status when appropriate.

A Prediction may carry a subjective, explicitly uncalibrated probability. It becomes empirically calibrated only with a reproducible report for a sufficiently matched population, method and horizon, including sample size, scoring rule, uncertainty intervals and drift checks. Forecast probabilities remain separate from ordinal confidence in supporting research.

Source independence is assessed by upstream origin, acquisition and method. Reposts, shared datasets and derivative summaries ordinarily collapse to one group. Segregated investigators using the same model, prompt pattern or corpus still share failure modes. Track the common sources and methods when weighing independence. Corroboration requires underlying evidence or substantive reproduction within scope. Agreement among model outputs has no verification effect by itself.

Downstream consumers resolve both the pinned evidence lineage and the current correction or revocation status. Historical records retain the exact evidence and assessment used at the time. New recommendations surface contrary evidence and known corrections before eligibility. A redacted dossier advertises suppressed lineage where this metadata may be disclosed under policy.
