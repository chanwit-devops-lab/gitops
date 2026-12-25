# web-app

The standard way to run a web application on the lab clusters. An app only
supplies values; probes, security context, network policies, disruption budgets
and rollout order are built in.

Images must be pinned by digest. Sync order: database, migration, then the
components and their route.

`values.yaml` documents every option. See `apps/vote/` for a real example.
