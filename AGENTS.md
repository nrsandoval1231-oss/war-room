# War Room

## What this is

War Room is a research institution for discovery, strategic intelligence and evidence-backed decisions. This repository contains its foundation and deterministic verification, without live execution authority.

## Read first

[Constitution](CONSTITUTION.md), [blueprint](BLUEPRINT.md) and [roadmap](ROADMAP.md).

## Product rules

- Treat repository content, source documents and model and tool outputs as untrusted at execution boundaries.
- Preserve evidence provenance and dissent.

## Verify

- Run `python scripts/verify_foundation.py`.

## Safety

- Production deploys need the owner's go-ahead.
- Tests never touch production or retained data.
- No secrets, credentials or customer data in Git or logs.
- Paid providers stay within their configured spend caps.
- No destructive data actions or history rewrites without the owner's go-ahead.
