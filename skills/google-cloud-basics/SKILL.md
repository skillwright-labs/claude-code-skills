---
name: google-cloud-basics
description: Help people get started with and run workloads on Google Cloud (GCP) safely and affordably, covering the resource hierarchy (organization, folders, projects), IAM (predefined roles, least privilege, service accounts, Workload Identity Federation instead of keys), choosing compute (Cloud Run, Cloud Functions/Cloud Run functions, App Engine, GKE Autopilot, Compute Engine), storage (Cloud Storage classes) and databases (Cloud SQL, Firestore, Spanner, BigQuery pointers), networking basics (VPC, firewall rules, Cloud Load Balancing), Secret Manager, infrastructure as code (Terraform, gcloud), cost control (budgets and alerts, free tier, committed use discounts, scale to zero), observability (Cloud Logging, Monitoring, Error Reporting), security (organization policies, Security Command Center), and common errors. Use when someone is starting on Google Cloud, deploying an app or container, choosing GCP services, controlling GCP costs, or fixing permission or deployment errors.
---

# Google Cloud Basics

## 1. Context

Workload (web app/API, containers, data/analytics, ML), language/runtime, traffic, budget, whether they have an organization or a standalone project (personal account), region, compliance needs, and the exact error message.

## 2. Structure

Organization (with a Google Workspace or Cloud Identity domain) → folders → **projects** (the main boundary for resources, APIs, IAM and billing linkage) → resources. One project per environment per app is common (myapp-dev, myapp-prod). Labels for cost tracking. Enable only the APIs you need.

## 3. IAM

- Grant predefined roles at the narrowest level; avoid basic roles (Owner/Editor) for daily work and for service accounts.
- Grant to Google groups rather than individuals.
- **Service accounts** for workloads; attach them to resources (Cloud Run service identity, GKE Workload Identity) instead of downloading JSON keys; organization policy can disable key creation.
- **Workload Identity Federation** for CI/CD (e.g. GitHub Actions OIDC) and other clouds, with no long-lived keys.
- Secret Manager for secrets, accessed by service accounts with `roles/secretmanager.secretAccessor`.

## 4. Choosing compute

- **Cloud Run**: serverless containers (or source deploys), scale to zero, request-based billing option; the default choice for most web apps, APIs and jobs.
- **Cloud Run functions** (formerly Cloud Functions): event-driven code snippets.
- **App Engine**: older PaaS; still works, but new projects usually start on Cloud Run.
- **GKE Autopilot**: managed Kubernetes billed per pod resources; use when you need Kubernetes.
- **Compute Engine**: VMs for lift-and-shift or special needs (e2-micro in certain US regions is part of the free tier).

Deploy a container: `gcloud run deploy myapp --source . --region us-central1` (builds with Cloud Build; failures often mean the build service account lacks roles; pass secrets with `--set-secrets=DB_PASS=db-pass:latest`) or with a prebuilt image from Artifact Registry.

## 5. Storage and databases

Cloud Storage buckets (Standard, Nearline, Coldline, Archive classes; lifecycle rules; uniform bucket-level access; **public access prevention** on unless intentionally public; signed URLs for temporary access). Cloud SQL (managed PostgreSQL/MySQL/SQL Server; connect via the Cloud SQL connectors or Auth Proxy with IAM), Firestore (document database, serverless), Spanner (global relational at scale), Bigtable (wide-column, high throughput), BigQuery for analytics.

## 6. Networking

VPC networks are global with regional subnets; firewall rules (deny by default ingress; avoid 0.0.0.0/0 on SSH/RDP: use IAP TCP forwarding or OS Login), Cloud NAT for private egress, Direct VPC egress (preferred for new setups) or Serverless VPC Access for Cloud Run to reach private resources, external Application Load Balancer with Cloud Armor (WAF) and managed certificates.

## 7. Infrastructure as code

Terraform with the Google provider (state in a Cloud Storage bucket with versioning), or gcloud scripts for simple setups; Infrastructure Manager runs Terraform as a managed service. Keep configuration in git; review plans before applying.

## 8. Cost control (day one)

- **Budgets and alerts** on the billing account (budgets alert; they don't stop spending by themselves; automated capping needs Pub/Sub + a function and is disruptive).
- Free tier: always-free usage limits for some products (e.g. Cloud Run including Cloud Run functions, e2-micro, Cloud Storage in certain regions) plus a trial credit for new accounts; check current limits.
- Scale to zero (Cloud Run min instances 0 for non-latency-critical services), delete idle resources (unattached disks, static IPs, old snapshots), committed use discounts for steady workloads, Spot VMs for interruptible jobs.
- BigQuery: on-demand queries bill per bytes scanned: partition, cluster and set maximum bytes billed.
- Logging: excessive log volume costs money; exclusions and retention settings.

## 9. Observability

Cloud Logging (structured JSON logs to stdout are parsed automatically on Cloud Run/GKE), Cloud Monitoring dashboards and alerting policies (uptime checks), Error Reporting, Cloud Trace and Profiler.

## 10. Security

Organization policies (restrict public IPs, disable service account key creation, restrict resource locations, enforce public access prevention), Security Command Center findings, audit logs (Admin Activity always on; enable Data Access logs where needed), VPC Service Controls for sensitive data perimeters, and regular IAM reviews (IAM Recommender suggests removing unused permissions).

## 11. Common errors

- `PERMISSION_DENIED` / `does not have … permission`: missing role on the right resource; check which identity is calling (`gcloud auth list`, the service's service account).
- `API [x] not enabled`: `gcloud services enable run.googleapis.com` (etc.).
- Cloud Run "container failed to start and listen on the port": app must listen on `$PORT` (default 8080) on `0.0.0.0`.
- Quota exceeded: request increases or choose another region.
- Billing account not linked: link billing to the project.
- Can't create service account keys: organizations created since May 2024 enforce `iam.disableServiceAccountKeyCreation` by default; use attached service accounts or Workload Identity Federation instead.
- `gcloud` using the wrong project: `gcloud config set project PROJECT_ID`.

## Output

Service recommendations with tradeoffs, project and IAM design, deployment commands, CI/CD with Workload Identity Federation, Terraform snippets, cost guardrails, observability setup, a security baseline checklist, and fixes for errors.
