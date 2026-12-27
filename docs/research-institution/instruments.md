# External instrument adoption and licensing

The links pin inspected source commits. CI, tests and regression fixtures
are evidence of maintained verification surfaces. Runtime, performance and
scientific claims require a clean replay with the selected data and versions.
No external instrument is an immediate dependency. Begin with a bounded
statistical protocol using a small numerical stack selected and locked at
the implementation gate. Retain distribution and data-rights review in the
deployment decision.

| Project and disposition | Implemented interfaces and suitable boundary | License, cost and evidence |
| --- | --- | --- |
| OpenBB — indirect dependency candidate | Provider `Fetcher` separates query transformation, extraction and normalized output. FRED commodity fetcher is concrete. Prefer an ARGUS-owned allowlisted connector where it preserves provider identifiers, timestamps, vintages and raw-response hashes. Use official direct sources initially. | Apache-2.0 with applicable notices and patent terms. Provider data, keys, quotas and redistribution terms remain separate. Select extensions to avoid full platform dependency. Fetcher tests and platform workflows are present. [Source](https://github.com/openbb-finance/OpenBB/tree/97d575ea360144bafb71e986040f27f9df5d6cef) |
| VectorBT — rejected for current commercial adoption | `Portfolio.from_orders`, `from_signals`, `from_order_func` and Numba simulation enable fast sweeps. Useful only behind a laboratory runner if rights and timing semantics are approved. The pilot measures forecast error and needs no simulator. For a later independent simulator consider LEAN. | Apache-2.0 with Commons Clause. Fee-based hosting, consulting/support or other offerings whose value derives substantially from VectorBT can fall under the defined sale restriction. Internal research and commercial distribution need separate analysis against the exact artifact and use. Obtain counsel or written rights before adoption. NumPy/pandas/Numba and sweep CPU/memory costs. Tests and CI exist. [License and source](https://github.com/polakowo/vectorbt/tree/16eae937db92ce990db544af5ac9434b1b1f4226) |
| Microsoft Qlib — later-stage capability | `DatasetH.prepare` yields named time segments. Model and recorder interfaces support learned features and tracked runs. Use as isolated modeling instrument only when simple baselines justify its cost. Keep publication timing, fit windows and adjudication external to Qlib. | MIT notice required. Dataset conversion and storage, compiled extensions, model-specific ML libraries and MLflow tracking add costs. Source and package CI and test suites exist. Treat configs and serialized artifacts as untrusted. [Source](https://github.com/microsoft/qlib/tree/54355232463878d2eebb91fe0ee5fa7fa1f5976c) |
| QuantConnect LEAN — later-stage capability | Event-driven engine, security models and backtesting brokerage can independently check hypothetical fills after a research signal earns follow-up. Feed identical locked input data through an independent simulation with brokerage/network capabilities excluded. | Apache-2.0. Review feed and cloud entitlements separately. .NET, optional Python/container tooling, exchange calendars and historical corporate-action maps add maintenance. Many explicit regression algorithms exist. [Source](https://github.com/QuantConnect/Lean/tree/bbcf0cbc645931a276c63f0833f48812c1e2e738) |
| FinRL — later-stage capability | `StockTradingEnv.step` models actions, cash, holdings and transaction costs, with agent framework integrations. An offline instrument could benchmark adaptive policies after simpler methods. This overlaps existing owner-side experimental financial learning. | MIT notice required. Gymnasium, numerical stack and optional deep RL trainers add runtime and tuning cost. Environment tests and CI are present. Simulated reward gives narrow evidence about the tested environment. [Source](https://github.com/AI4Finance-Foundation/FinRL/tree/d08e638dc7cafd374a631d48573ad354b37687ad) |
| FinRL-Trading — rejected alternative | Backtest engine, strategy interface and data fetcher coexist with broker execution paths, a dashboard and operational settings. Existing owner-side financial system already provides adjacent strategy and execution workflows. Inspect backtest ideas alone if needed. | Apache-2.0. Data/broker terms, secrets, stores, deployment and ML libraries expand cost and privileges. Examples and recent fixes provide source evidence. No independent acceptance or maintained GitHub workflow was observed at the inspected tree. [Source](https://github.com/AI4Finance-Foundation/FinRL-Trading/tree/4409abe925c904e570be78ebfb5e77ac3491dff8) |
| Riskfolio-Lib — later-stage capability | `Portfolio.optimization` and `rp_optimization` consume returns and constraints. Use a bounded solver call if a future mission needs allocations, with independent constraint and feasibility checks. No forecast role. | BSD-3-Clause terms. CVXPY/solver versions and any proprietary solver terms require separate review. Check numerical compatibility, optimizer status/tolerances and install footprint. Tests and build workflows exist. [Source](https://github.com/dcajasn/Riskfolio-Lib/tree/344b899eb72e5636330647f08e3c5d88a8f71a84) |
| Microsoft RD-Agent — architectural reference | Proposal, runner, feedback, trace and workflow components implement iterative research development. Assess one proposed component at a time behind a lab boundary. | MIT notice required. Model traffic, generated-code isolation, Docker/Conda and scenario dependencies increase cost. CI and scenario tests exist. Their coverage does not establish independent findings or institutional authorization. [Source](https://github.com/microsoft/RD-Agent/tree/484776c211e4fbbeef03e0ec00d6bbee7362a4f4) |

For any future adoption record a release or reviewed commit, package and image
digests, transitive lock, notices, solver/runtime compatibility, security
review, permitted data use and a clean replay before enabling the capability.
Pinned audit commits identify inspected upstream source. A runtime lock is
part of the gated implementation.

## RD-Agent component assessment

| Function | Source evidence and potential reuse |
| --- | --- |
| Hypotheses | `rdagent/core/proposal.py` defines hypotheses, generators and hypothesis-to-experiment conversion. Use the structured candidate template for ideation only, mapping to War Room hypotheses with explicit falsifiers. Freeze hypotheses and budget before admitting generated suggestions. |
| Planning | `components/workflow/rd_loop.py` wires scenario-selected components and feature plans, with optional human interaction. Useful pattern for an experiment proposal. War Room retains authorization and scenario scope. |
| Implementation | Developer/coder interfaces create experimental workspaces. Qlib factor and model runners in `scenarios/qlib/developer` have distinct processing paths. Consider a narrow runner later when repeated workload justifies it, through approved implementation or sandbox boundaries. |
| Refinement | Feedback and SOTA references inform later proposals. This is useful during discovery. Freeze all model and protocol choices before external holdout measurement. |
| Scheduling | `utils/workflow/loop.py` has step sequencing, per-step semaphores, limits, withdrawal and session serialization. Reuse patterns only if multiple bounded experiments outgrow the local worker. Workflow checkpoints are trusted internal state and unsuitable as portable institutional receipts. |
| Evaluation | Factor runner calculates information coefficients and deduplicates candidates. Model runner returns scenario metrics. Maintain independent domain validation and disjoint holdouts outside the loop. |
| Memory | `Trace` records experiment/feedback nodes and parent links and can link a scenario knowledge base. Translate lineage into dossier references. Keep existing Monolith custody and ATHENA reserves. |
| Failure analysis | `ExperimentFeedback.from_exception` retains a failure in feedback. Export machine-readable failure categories, sanitized attempt summaries and deviations through the local receipt contract. Retain any necessary raw logs only in restricted local custody under the applicable retention policy. Review and redact credentials, customer records and private inputs before exporting diagnostics. Record the restricted artifact digest and access limitations when permitted. Feedback judgments require independent review. |

RD-Agent iterates on a technical objective. War Room compares competing
explanations and retains independent institutional judgment. ARGUS owns
source-grounded research and has no need for a second discover-and-synthesize
pipeline. GENESIS demonstrates the complementary pattern of frozen protocol,
raw serialized artifacts and independent checks. ATHENA provides the stronger
boundary for independent promotion, disjoint reserves and rollback. If an
RD-Agent component is trialed, preregister matched resource and dataset caps,
use a frozen human/deterministic baseline, grade correct, reproducible
experiments and failure attribution with blinded evaluation, and compare
elapsed time and total resource use. Admit it only on a reproducible gain
at the independently verified quality bar. [Pinned workflow and scenarios](https://github.com/microsoft/RD-Agent/tree/484776c211e4fbbeef03e0ec00d6bbee7362a4f4/rdagent)
