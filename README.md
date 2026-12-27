# War Room

War Room is a research institution for discovery, strategic intelligence, and
evidence-backed decisions. This repository contains its proposed institutional
foundation, deterministic verification tooling, a private offline SQLite research kernel and a separate synthetic quantitative pilot.

Start with the [Constitution](CONSTITUTION.md), [Blueprint](BLUEPRINT.md),
[Roadmap](ROADMAP.md), and [Foundation status](FOUNDATION-STATUS.md).
The [acceptance matrix](docs/phase-0/matrix.json) maps each Phase 0 requirement to
its evidence. The repository provides no live execution authority.

## Builder handoff

[STATE.md](STATE.md) · [MISSION.md](MISSION.md) · [AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [MEMORY.md](MEMORY.md)

[CONSTITUTION.md](CONSTITUTION.md) · [BLUEPRINT.md](BLUEPRINT.md) · [FOUNDATION-STATUS.md](FOUNDATION-STATUS.md) · [ROADMAP.md](ROADMAP.md)

## Run an offline mission


Install the pinned validator dependencies with
`python -m pip install -r requirements-phase0.txt`. The CLI reads a private
local SQLite ledger under the current OS account. Use a fresh directory
created with `mktemp -d` for the demo.

```sh
ledger=$(mktemp -d)
python -m warroom --ledger "$ledger" submit missions/examples/offline-demo.json
python -m warroom --ledger "$ledger" grant offline-demo <proposal-sha256>
python -m warroom --ledger "$ledger" run offline-demo
python -m warroom --ledger "$ledger" digest offline-demo
python -m warroom --ledger "$ledger" grant-read offline-demo <dossier-sha256>
python -m warroom --ledger "$ledger" export offline-demo
python -m warroom --ledger "$ledger" decide offline-demo <dossier-sha256> defer "Fixture evidence only"
```

Substitute the hashes printed by submit and digest. Status, pause, resume
and cancel are also available. Export issues an append-only access event.
The dossier content retains its seal when a human decision is appended.
`python -m unittest discover -s tests -v` exercises the offline workflow.
See [verification and known limits](docs/research-institution/kernel-evidence.md).
