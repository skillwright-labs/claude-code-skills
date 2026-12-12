---
name: kubernetes-basics
description: Deploy, configure and troubleshoot applications on Kubernetes, covering Deployments, Services, Ingress/Gateway API, ConfigMaps and Secrets, resource requests and limits, probes, scaling (HPA), namespaces and RBAC basics, Helm and Kustomize, local clusters (kind, minikube, k3d), and debugging pods stuck in Pending, CrashLoopBackOff or ImagePullBackOff with kubectl. Use when someone is deploying to Kubernetes, writing manifests or Helm charts, or debugging a cluster workload.
---

# Kubernetes Basics

## 1. Context

Cluster type (EKS, GKE, AKS, k3s, kind/minikube locally), Kubernetes version (`kubectl version`), current context and namespace (`kubectl config current-context`), how deployments happen (kubectl apply, Helm, Kustomize, Argo CD/Flux GitOps), and ingress controller in use. **Confirm the context before any change**; production and staging contexts look alike.

## 2. A complete minimal app

```yaml
apiVersion: v1
kind: ConfigMap
metadata: { name: web-config }
data: { LOG_LEVEL: info }
---
apiVersion: apps/v1
kind: Deployment
metadata: { name: web, labels: { app: web } }
spec:
  replicas: 2
  selector: { matchLabels: { app: web } }
  template:
    metadata: { labels: { app: web } }
    spec:
      containers:
        - name: web
          image: ghcr.io/example/web:1.4.2
          ports: [{ containerPort: 8080 }]
          envFrom: [{ configMapRef: { name: web-config } }]
          resources:
            requests: { cpu: 100m, memory: 128Mi }
            limits: { memory: 256Mi }
          readinessProbe: { httpGet: { path: /healthz, port: 8080 }, periodSeconds: 5 }
          livenessProbe: { httpGet: { path: /healthz, port: 8080 }, initialDelaySeconds: 10 }
          securityContext: { runAsNonRoot: true, runAsUser: 10001, allowPrivilegeEscalation: false, capabilities: { drop: [ALL] }, seccompProfile: { type: RuntimeDefault } }
---
apiVersion: v1
kind: Service
metadata: { name: web }
spec:
  selector: { app: web }
  ports: [{ port: 80, targetPort: 8080 }]
```
The image must be able to run as UID 10001 (with `runAsNonRoot`, a root image is refused at startup); these settings also satisfy the "restricted" Pod Security level. Pin image tags (not `latest`). Readiness controls traffic; liveness restarts stuck containers (don't make liveness depend on external services). Set memory limits; CPU limits are optional and can cause throttling.

## 3. Config and secrets

ConfigMaps for non-secret config; Secrets for credentials (base64 is encoding, not encryption: enable encryption at rest, restrict RBAC, or use External Secrets/Sealed Secrets/a cloud secret manager). Don't commit plain Secret manifests to git.

## 4. Exposing apps

Service types: ClusterIP (internal), NodePort, LoadBalancer (cloud LB). HTTP routing via an Ingress with an installed controller, or the Gateway API (Gateway + HTTPRoute), which is the successor model; check what the cluster supports. The Ingress API is frozen (not removed), and the community ingress-nginx controller has been retired, so plan new work on a maintained controller or the Gateway API. TLS with cert-manager.

## 5. Debugging

```
kubectl get pods -n <ns> -o wide
kubectl describe pod <pod> -n <ns>        # events at the bottom
kubectl logs <pod> -n <ns> [-c container] [--previous]
kubectl events -n <ns>                    # sorted; or kubectl get events --sort-by=.metadata.creationTimestamp
kubectl exec -it <pod> -n <ns> -- sh
kubectl port-forward svc/web 8080:80 -n <ns>
```
- **Pending**: insufficient CPU/memory for requests, node selectors/taints, unbound PersistentVolumeClaims.
- **ImagePullBackOff**: wrong image name/tag, private registry without `imagePullSecrets`, wrong architecture.
- **CreateContainerConfigError**: a referenced ConfigMap/Secret or key is missing, or `runAsNonRoot` with an image that runs as root.
- **CrashLoopBackOff**: app exits; check `logs --previous`, missing env/config, failing liveness probe, wrong command.
- **OOMKilled**: raise memory limit or fix the leak.
- Service not reachable: selector labels don't match pod labels (`kubectl get endpointslices -n <ns> -l kubernetes.io/service-name=web`), wrong `targetPort`, readiness failing.

## 6. Scaling and rollouts

`kubectl rollout status deploy/web`, `kubectl rollout undo deploy/web`; HorizontalPodAutoscaler on CPU/memory (requires metrics-server) or custom metrics; PodDisruptionBudgets for availability during node maintenance.

## 7. Packaging

Helm for reusable/parameterized charts (`helm template` to inspect output, `helm upgrade --install`, values per environment); Kustomize for overlays on plain YAML (`kubectl apply -k`). Keep manifests in git; validate with `kubectl apply --dry-run=server` and `kubectl diff`.

## Safety

Never run `kubectl delete` on namespaces, PVCs or resources in production without explicit confirmation of the context and namespace; prefer `--dry-run` and `diff` first.

## Output

Manifests or chart changes, the exact kubectl/helm commands with namespace and context, and the checks that confirm the change worked.
