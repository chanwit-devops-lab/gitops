# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml==6.0.3"]
# ///
"""Render everything Argo CD would deploy into .rendered/, so CI can check it."""
import pathlib
import shutil
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / ".rendered"
KUBE_VERSION = "1.35.8"


def helm(name, namespace, chart_args, value_files, target, extra=()):
    cmd = ["helm", "template", name, *chart_args, "--namespace", namespace,
           "--kube-version", KUBE_VERSION, "--include-crds", "--skip-tests", *extra]
    for f in value_files:
        if f.exists():
            cmd += ["--values", str(f)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"{target.relative_to(OUT)}: helm failed\n{result.stderr}")
    target.write_text(result.stdout)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    count = 0
    for addons in sorted(ROOT.glob("clusters/*/addons.yaml")):
        cluster = addons.parent.name
        (OUT / cluster).mkdir(parents=True)
        for a in yaml.safe_load(addons.read_text()):
            target = OUT / cluster / f"{a['name']}.yaml"
            if "chart" in a:
                repo = a["repoURL"]
                source = ([a["chart"], "--repo", repo] if repo.startswith("https://")
                          else [f"oci://{repo}/{a['chart']}"])
                values = ROOT / "platform" / a["name"]
                helm(a["name"], a["namespace"], [*source, "--version", a["version"]],
                     [values / "values.yaml", values / f"values-{cluster}.yaml"], target,
                     ["--set", f"global.clusterName={cluster}"])
            else:
                files = sorted((ROOT / a["dir"]).glob("*.yaml"))
                if not files:
                    sys.exit(f"{addons}: {a['dir']} has no manifests")
                target.write_text("\n---\n".join(f.read_text() for f in files))
            count += 1
    for env in sorted(ROOT.glob("apps/*/*prod.yaml")):
        app = env.parent
        (OUT / f"app-{env.stem}").mkdir(parents=True, exist_ok=True)
        helm(app.name, app.name, [str(ROOT / "charts" / "web-app")],
             [app / "values.yaml", env], OUT / f"app-{env.stem}" / f"app-{app.name}.yaml")
        count += 1
    for f in sorted((ROOT / "bootstrap").glob("*.yaml")):
        (OUT / f"bootstrap-{f.name}").write_text(f.read_text())
    print(f"rendered {count} applications")


main()
