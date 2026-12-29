# gitops

Desired state of every lab cluster. Argo CD on the `gitops` cluster syncs it, so
a merge to `main` is a deployment and a revert is a rollback.

| Directory | Contents |
|---|---|
| `bootstrap/` | Argo CD projects, repositories and ApplicationSets, synced by the root Application |
| `clusters/<cluster>/addons.yaml` | Which platform components a cluster runs, and their versions |
| `charts/web-app/` | Standard chart for web applications |
| `apps/<app>/` | Shared values, plus one file per environment (`prod.yaml`) |
| `platform/<component>/` | Shared values. `values-<cluster>.yaml` overrides them for one cluster |

The tools on `platform-dev` are listed in the `gitops-platform` repo instead;
`bootstrap/gitops-platform.yaml` reads them from there.

To add a component, create `platform/<component>/` and list it in the
`addons.yaml` of each cluster that needs it.

Check a change before opening a PR (needs Helm and uv):

```bash
uv run scripts/render.py   # writes the manifests to .rendered/
```
