# Distributed-generation predictive information

## Question and decision

Investigate whether publicly available natural gas pricing, electricity
demand and data center infrastructure investment indicators provide
statistically defensible predictive information concerning publicly traded
distributed-generation companies. The institutional decision is whether to
commission replication, close this hypothesis family or abstain pending
suitable data. Authorization for this draft would cover contained research
only. Broker credentials, order submission and live financial execution
are prohibited.

## Frozen hypothesis family

- **H0**. The public indicators add no out-of-sample predictive information
  about forward returns after benchmark and lagged market controls.
- **H1**. Lagged released Henry Hub price changes add predictive information.
  A fuel cost channel and a substitute-price channel allow opposite signs.
- **H2**. Lagged released regional electricity demand growth, aggregated by
  a fixed published weighting rule, adds predictive information.
- **H3**. Lagged public data center investment disclosures add predictive
  information. Changes in reported aggregate capital expenditure can proxy
  investment only for disclosures that identify data center infrastructure.
- **H4**. The three approved families jointly add predictive information.
  Market/sector momentum, broad capital expenditure and changes in the
  constituent universe are competing explanations.

Freeze the four incremental comparisons, target, lag, benchmark, metric,
split, minimum effect and uncertainty rule before outcome access. Register
rejected proxy definitions and tests, including revisions caused by data
gaps. Treat directional and outlier findings as exploratory unless
independently preregistered.

## Data and availability

| Input | Candidate and admission rule |
| --- | --- |
| Natural gas | EIA Henry Hub spot price through EIA or FRED/ALFRED `DHHNGSP`. Retain release/vintage metadata and derive a monthly change using only observations verifiably available at cutoff. [EIA series](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm) · [ALFRED](https://alfred.stlouisfed.org/series?seid=DHHNGSP) |
| Electricity | EIA Electric Power Monthly retail sales by region or the EIA 930 demand series with archived availability and revisions. Prespecify a single series and weights from discovery, with year-on-year growth and missing-region rules. [Electric Power Monthly](https://www.eia.gov/electricity/monthly/) · [EIA grid monitor](https://www.eia.gov/electricity/gridmonitor/) |
| Infrastructure | SEC EDGAR 10-K/10-Q cash-flow tables and sourced infrastructure disclosure. Freeze reporting-company set and textual tagging rubric before holdout. Capture accepted timestamp and filing accession. Exclude generic capex from the main proxy if infrastructure attribution cannot be verified. Evaluate realized filings, announcements and construction proxies as separate concepts. [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) |
| Universe | Start from historical US-listed common stocks and point-in-time filings. Assign quarter-by-quarter eligibility from the latest available filings using a reviewed rubric for material distributed-generation product or service revenue, including behind-the-meter generation and fuel cells. Freeze a numerical materiality rule and adjudicate ambiguous segment disclosures during discovery. Keep inactive and delisted constituents, date-effective identifiers and classification evidence. |
| Returns and benchmarks | Require dated listings, adjusted total returns with corporate actions and delisting returns, including a broad US total-return benchmark and matched utility/industrial controls. A licensed survivorship-aware source such as CRSP is a conditional candidate. Confirm rights, coverage, vintage and access before committing. Public issuer data alone does not establish a complete return panel. |

Each row manifest contains source ID, URI or accession, immutable hash,
observation period, publication timestamp or date granularity, first
verifiable available timestamp, UTC prediction cutoff, vintage/supersession
key, retrieval date, transformation hash, rights and missingness.
Use as-of joins only, including for the eligibility rubric. When availability
is known only by date, use the next full regular trading session or a later
verified bound. Keep official revisions in a separate sensitivity analysis.
Stop before modeling if the research team cannot demonstrate defensible
availability, universe completeness or reproducibility within data terms.

## Prespecified execution proposal

- Use monthly decision cutoffs at regular-session close, forecast next
  month from the next session's close, and compute equal-weight eligible
  basket return in excess of a broad US total-return benchmark. Log
  stock-level returns and market concentration for sensitivity. Specify
  exact holiday, missing record, corporate-action and delisting rules in the
  sealed implementation manifest.
- Proposed disjoint periods are 2010–2016 discovery, 2017–2020 validation
  and 2021–2025 measurement. These dates are candidates subject to
  timestamp coverage, sample adequacy and a review of prior consumption.
  Preregister a successor period or prospective reserve before accessing
  any replacement data. Any previously examined measurement reserve is
  exploratory only. Add a one-month buffer at split boundaries and purge
  labels that overlap a subsequent evaluation fold.
- Compare a trailing mean and fixed low-dimensional ridge regression with
  market/sector and lagged-return controls. Use the fixed regression as the
  primary comparator and add each family alone and all jointly. Standardize
  with training-only moments. Choose from at most three fixed ridge
  penalties in validation; seal the choice, features and transformations
  before measurement. Walk forward with an expanding past-only window and
  use outcomes only after their horizon closes. No feature hunting or
  holdout-driven changes.
- Primary effect is relative mean squared forecast error reduction versus
  the fixed control model. Proposed meaningful effect is at least 2% and a
  family-adjusted 95% lower confidence bound above zero, obtained from
  paired month-level loss differentials using a prespecified moving-block
  bootstrap (initial proposal six-month blocks and 5,000 seeded draws).
  Use simultaneous lower bounds across the four comparisons under a frozen
  Bonferroni procedure. For each paired circular moving-block bootstrap draw,
  recompute the relative effect. The lower bound is the 1.25th percentile
  across draws for each comparison, giving a family-wise 95% one-sided bound
  under the prespecified bootstrap approximation. Report validation/measurement effect,
  intervals, effective sample size, errors, and missingness. An independent
  reviewer approves power/precision based only on discovery before freeze.
  Low power, unstable estimates or insufficient coverage produce
  inconclusive findings. A precise interval excluding the meaningful
  improvement supports a negative result.
- Prespecify high/low gas and load regimes using discovery-only thresholds,
  plus leave-one-issuer-out and vintage lag sensitivity. Report their sample
  sizes and whether concentration, regime changes or benchmark selection
  changes the conclusion. Sensitivities are diagnostic. No additional claim
  enters the confirmatory family after measurement.
- Budget proposal is one worker, two CPU cores, 4 GiB RAM, 2 GiB of
  artifacts and 30 minutes per frozen replay. One sealed measurement and
  one independent replay, with zero paid provider calls unless separately
  authorized. Preserve denied, timed-out and failed attempts. Begin with
  audited snapshots, a table/array library and a small vetted regression
  and resampling implementation or library. Lock dependencies before run.
- Forecast accuracy is the only primary objective. An optional separately
  authorized economic sensitivity would use next-session executable
  hypothetical prices, fixed turnover and spread/fee assumptions, capped
  order size relative to lagged traded volume and a stressed slippage
  scenario. Missing quote or liquidity evidence leaves economic
  applicability unverified. A historical simulation does not establish
  prospective profitability.

## Independent admission and verification

Before measurement, a reviewer checks frozen hypothesis registration,
point-in-time metadata and a sample of as-of joins, validates the
inclusion/exclusion and delisting policy, scans outcome leakage in all
preprocessing, confirms sealed reserve access and verifies denominators,
controls and power. A distinct reproducer regenerates folds, transforms,
predictions and uncertainty on pinned input digests and lock, checks
benchmark arithmetic and placebo timing shifts, and recomputes the
primary metric and multiplicity adjustment independently. Agree numerical
tolerances and canonical digest checks before execution. Log model trials
and every deviation from the sealed plan. A material defect blocks a
consequential conclusion until the reviewer resolves it and documents
whether affected data remain eligible.

Deliver the signed or trusted-ledger verification record and sealed dossier
with protocol and reviewer assignments, source rights and timing, manifests,
code and package hashes, commands/seeds, raw predictions/results, negative
results, contradictions, open challenges, risk limits, reasoned decision and
conditions for follow-up. Label observations, inferences and uncertainty.
Restricted input bytes remain in approved custody with authorized
reproduction instructions. This specification contains no measured result.
