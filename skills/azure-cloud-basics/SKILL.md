---
name: azure-cloud-basics
description: Help people get started with and run workloads on Microsoft Azure safely and affordably, covering the resource hierarchy (tenant, management groups, subscriptions, resource groups), Microsoft Entra ID identities and RBAC (least privilege, managed identities instead of secrets), choosing compute (App Service, Azure Functions, Container Apps, AKS, VMs), storage (Blob, Files) and databases (Azure SQL, Cosmos DB, PostgreSQL flexible server), networking basics (VNets, NSGs, private endpoints), Key Vault for secrets, infrastructure as code (Bicep, Terraform, azd), cost control (budgets and alerts, reservations, auto-shutdown, free tier limits), monitoring (Azure Monitor, Application Insights, Log Analytics), security baseline (MFA, Defender for Cloud, Policy), and common errors. Use when someone is starting on Azure, deploying an app, choosing Azure services, controlling Azure spending, or fixing Azure permission or deployment errors.
---

# Azure Cloud Basics

## 1. Context

Workload (web app, API, data pipeline, ML, lift-and-shift VMs), language/runtime, expected traffic, budget, whether they have an Azure subscription and what kind (free account, pay-as-you-go, enterprise), compliance needs, region, and the exact error (including correlation ID) for failures.

## 2. Structure

Tenant (Microsoft Entra ID directory) → management groups → **subscriptions** (billing and access boundary) → **resource groups** (lifecycle containers: things deployed and deleted together) → resources. Use separate subscriptions or at least resource groups for prod vs. non-prod; consistent naming and tags (owner, environment, cost center).

## 3. Identity and access

- Enforce MFA for all users (Azure now requires MFA for portal, CLI and other management sign-ins; workload identities are exempt, so automation should use managed identities or service principals, not user accounts).
- Assign Azure RBAC roles at the narrowest scope (resource group or resource) to groups, not individuals; avoid Owner for daily work; use Privileged Identity Management for just-in-time admin where available.
- **Managed identities** for apps to access other Azure resources (no secrets in code); otherwise store secrets in **Key Vault**, with RBAC on the vault.
- Service principals with federated credentials (OIDC) for CI/CD (e.g. GitHub Actions) instead of client secrets.

## 4. Choosing compute

- **App Service**: managed web apps and APIs (code or containers), deployment slots, autoscale; simplest for typical web apps.
- **Azure Functions**: event-driven serverless (HTTP, queues, timers); Flex Consumption is the pay-per-use plan for new apps (the Linux Consumption plan is legacy).
- **Container Apps**: serverless containers with scale-to-zero, revisions, Dapr; good middle ground before Kubernetes.
- **AKS**: full Kubernetes when you need it (more ops work).
- **VMs**: lift-and-shift or special requirements; you patch and manage them.

Quick starts: `az webapp up` deploys code to App Service; `az containerapp up --source .` builds and deploys to Container Apps.

## 5. Data and storage

Blob Storage (objects; access tiers hot/cool/cold/archive; disable public access unless intended; use SAS tokens with short expiry or Entra auth), Azure Files (SMB/NFS shares), Azure SQL Database (managed SQL Server; serverless tier can auto-pause), Azure Database for PostgreSQL/MySQL flexible server, Cosmos DB (globally distributed NoSQL; choose partition keys carefully; watch RU costs). Enable backups/point-in-time restore and test restores.

## 6. Networking

VNets and subnets, Network Security Groups (allow only needed ports; no RDP/SSH open to the internet: use Azure Bastion or just-in-time access), private endpoints to keep PaaS traffic off the public internet, Application Gateway/Front Door for web traffic with WAF.

## 7. Infrastructure as code

Bicep (Azure-native, concise), Terraform (multi-cloud), or `azd` (Azure Developer CLI) templates for app + infrastructure. Example deployment: `az deployment group create -g my-rg -f main.bicep -p environment=dev`. Use `what-if` before applying (`az deployment group what-if …`). Keep everything in git; avoid manual portal changes in production.

## 8. Cost control (set up on day one)

- **Budgets with alerts** in Cost Management (at subscription or resource group scope). Budgets only alert; they don't stop resources (action groups can automate a response).
- Delete unused resources (orphaned disks, public IPs, old snapshots); auto-shutdown dev VMs; scale to zero where possible.
- Right-size SKUs; reservations or savings plans for steady workloads; Azure Hybrid Benefit for existing Windows/SQL licenses.
- Watch the free account: some services are free for 12 months or always-free up to limits; credits expire; review Cost Analysis weekly at first.
- Log Analytics ingestion and Application Insights data can be surprisingly expensive: set daily caps and sampling.

## 9. Monitoring

Application Insights for app telemetry (requests, failures, dependencies, traces), Azure Monitor metrics and alerts, Log Analytics with KQL queries, diagnostic settings to send resource logs, Service Health alerts for platform incidents.

## 10. Security baseline

Microsoft Defender for Cloud recommendations (secure score), Azure Policy to enforce rules (allowed regions, required tags, no public storage), Key Vault with soft delete and purge protection, TLS everywhere, regular review of role assignments, and resource locks on critical production resources.

## 11. Common errors

- `AuthorizationFailed`: missing RBAC role at the right scope (role assignments can take a few minutes to propagate).
- `ResourceProviderNotRegistered`/`MissingSubscriptionRegistration`: register the provider (`az provider register --namespace Microsoft.App`).
- Quota errors (`QuotaExceeded`, SKU not available in region): request a quota increase or choose another SKU/region.
- Name conflicts: storage accounts and some services need globally unique names (lowercase rules).
- App Service 500/503: check Log stream, Application Insights failures, app settings and startup command.

## Output

Service recommendations with tradeoffs, resource and identity design, Bicep/CLI snippets, CI/CD with OIDC, cost guardrails, monitoring setup, a security baseline checklist, and fixes for errors.
