# Release handoff

1. Export the staging records and run the report for `staging`.
2. For each failed service, record an owner and next action in the release notes.
3. Check any pending records separately: they aren't included in the failed
   service list and shouldn't be treated as passed.
4. Review production records separately so a staging pass isn't mistaken for a
   production result.

This report summarizes the export. The deployment system remains the source
of truth for whether a rollout is complete.
