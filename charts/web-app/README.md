# web-app

The standard way to run a web application on the lab clusters. An app only
supplies values; probes, security context, network policies, disruption budgets
and rollout order are built in.

Images must be pinned by digest. Private ones are pulled with the `ghcr-pull`
secret, which External Secrets puts in every application namespace.

Sync order: database, migration, then the components and their route.

`values.yaml` documents every option. See `apps/vote/` for a real example.
