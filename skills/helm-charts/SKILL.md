---
name: helm-charts
description: Write, package, deploy and debug Helm charts for Kubernetes, covering chart structure (Chart.yaml, values.yaml, templates, _helpers.tpl), Go templating and Sprig functions (include, tpl, toYaml with nindent, required, default), values design and schema validation (values.schema.json), dependencies and subcharts, hooks, upgrades and rollbacks, helm diff and --atomic style safety, linting and testing (helm lint, helm template, chart-testing, helm-unittest), OCI registries, secrets handling, Helm 3 vs. Helm 4 notes, GitOps with Argo CD or Flux, and common errors. Use when someone writes or fixes a Helm chart, templates Kubernetes manifests, debugs a failed helm install or upgrade, or packages an app for Kubernetes.
---

# Helm Charts

## 1. Context

Helm version (`helm version`: Helm 4 was released in late 2025; most Helm 3 charts still work, but check release notes for changed flags and behaviour), Kubernetes version, whether the chart is yours or third-party (prefer values overrides over forking), how it's deployed (CLI, CI, Argo CD, Flux), and the exact error plus `helm template` output for the failing manifest.

## 2. Chart structure

```
mychart/
  Chart.yaml            # apiVersion: v2, name, version (chart), appVersion (app)
  values.yaml           # defaults, documented
  values.schema.json    # optional JSON Schema validation of values
  templates/
    _helpers.tpl        # named templates (names, labels)
    deployment.yaml
    service.yaml
    ingress.yaml
    NOTES.txt
  charts/               # dependencies (helm dependency update)
```
Bump `version` on every chart change; `appVersion` tracks the application.

## 3. Templating patterns

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: {{ include "mychart.fullname" . }}
  labels:
    {{- include "mychart.labels" . | nindent 4 }}
spec:
  replicas: {{ .Values.replicaCount }}
  selector:
    matchLabels:
      {{- include "mychart.selectorLabels" . | nindent 6 }}
  template:
    metadata:
      labels:
        {{- include "mychart.selectorLabels" . | nindent 8 }}
      annotations:
        checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}
    spec:
      containers:
        - name: app
          image: "{{ .Values.image.repository }}:{{ .Values.image.tag | default .Chart.AppVersion }}"
          {{- with .Values.resources }}
          resources:
            {{- toYaml . | nindent 12 }}
          {{- end }}
          {{- with .Values.env }}
          env:
            {{- toYaml . | nindent 12 }}
          {{- end }}
```
- `include` (not `template`) so output can be piped to `nindent`.
- `{{-`/`-}}` trim whitespace; indentation errors are the most common bug: render with `helm template` to check.
- `required "image.repository is required" .Values.image.repository` for mandatory values.
- `with` and `range` change `.`; use `$` for the root context inside them.
- Quote strings that might be parsed as numbers/booleans (`{{ .Values.tag | quote }}`).
- The checksum annotation rolls pods when a ConfigMap changes (this example assumes the chart has a `configmap.yaml` template).
- Selector labels are immutable on Deployments: never put version labels in `selectorLabels`.

## 4. Values design

Sensible defaults that work out of the box, nested by component, documented with comments, no secrets in defaults, `values.schema.json` to catch typos and wrong types early, and environment overlays (`-f values-prod.yaml`) instead of copy-pasted charts.

## 5. Secrets

Don't commit plaintext secrets in values files. Options: reference existing Kubernetes Secrets by name, External Secrets Operator, Sealed Secrets, SOPS with helm-secrets, or CSI secret store drivers. Remember that Helm stores release manifests (including rendered Secrets) in the cluster as release secrets.

## 6. Install, upgrade, rollback

```bash
helm lint ./mychart
helm template myapp ./mychart -f values-prod.yaml | kubeconform -strict -summary   # validate rendered output
helm diff upgrade myapp ./mychart -f values-prod.yaml        # helm-diff plugin
helm upgrade --install myapp ./mychart -n prod --create-namespace -f values-prod.yaml --wait --timeout 5m
helm history myapp -n prod
helm rollback myapp <REVISION> -n prod
```
Use `--wait` so failures are detected; in Helm 3 `--atomic` rolls back automatically on failure. Helm 4 (v4.0.0, November 2025) renamed `--atomic` to `--rollback-on-failure` and `--force` to `--force-replace`, uses server-side apply by default for new installs, and `--wait` uses kstatus-based readiness. Hooks (`helm.sh/hook: pre-upgrade`) for migrations, with hook delete policies.

## 7. Testing and distribution

`helm lint`, `helm template` + schema validation (kubeconform), `ct lint`/`ct install` (chart-testing) in CI with kind, helm-unittest for template assertions, `helm test` with test pods. Publish to OCI registries (`helm push mychart-1.2.0.tgz oci://registry.example.com/charts`) or a chart repository; sign/verify with provenance or cosign.

## 8. GitOps

Argo CD and Flux render Helm charts themselves: values live in git, drift is reconciled, and `helm` CLI changes are overwritten; debug with the tool's rendered manifests and sync errors.

## 9. Common errors

- `YAML parse error … mapping values are not allowed`: indentation/nindent mistakes; render and inspect the line.
- `cannot patch … field is immutable`: selector or immutable field changed; recreate the resource deliberately.
- `another operation (install/upgrade/rollback) is in progress`: a previous release is stuck pending; check `helm history`, then roll back to the last deployed revision (if it's a first install stuck in `pending-install` with no deployed revision, `helm uninstall` and reinstall).
- `rendered manifests contain a resource that already exists`: resource created outside Helm; adopt it by adding label `app.kubernetes.io/managed-by=Helm` and annotations `meta.helm.sh/release-name` and `meta.helm.sh/release-namespace` or delete and recreate.
- `nil pointer evaluating interface {}`: missing nested value; use `default`, `dig` or `with`.
- Upgrade succeeds but pods don't change: config not in pod spec (add checksum annotation) or image tag unchanged with `IfNotPresent`.

## Output

Chart files and templates with correct indentation, values and schema design, safe install/upgrade/rollback commands, secret handling approach, CI test setup, and diagnosis of rendering or release errors.
