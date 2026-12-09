# Release Review Board

Summarize release outcomes and identify services that need follow-up.

## Quick start

Requires Python 3.11+. No third-party packages.

```sh
python3 app.py sample.json
```

## Preparing a release handoff

Supply a JSON array with `service`, `environment`, and `state` fields. A state is `passed`, `failed`, or `pending`. The output counts release records by state and lists failed services once each. It does not deploy or roll back anything.

Review one environment with `python3 app.py sample.json --environment staging`.
For a staging export with pending work, run `python3 app.py fixtures/rollout.json --environment staging` and follow the [handoff checklist](docs/release-handoff.md).

The CLI reads the specified local JSON file. It does not load integration configuration.
