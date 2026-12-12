---
name: terraform-infrastructure
description: Write, review and debug Terraform or OpenTofu infrastructure as code, covering providers and version pinning, resources, variables, outputs and locals, remote state and locking, modules, for_each vs count, data sources, workspaces and environments, plan/apply workflow in CI, importing existing resources, moved and removed blocks for refactoring, secrets handling, drift, and common errors. Use when someone is writing Terraform, has a confusing plan or state error, wants to structure modules and environments, or is importing existing cloud resources.
---

# Terraform Infrastructure

## 1. Context

Terraform or OpenTofu and version (`terraform version`), providers and versions, cloud(s), where state lives, how many environments, who runs apply (people or CI), and the full error or plan output. Never run `apply` (or suggest `-auto-approve`) against shared environments without a reviewed plan.

## 2. Project basics

```hcl
terraform {
  required_version = ">= 1.11"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 6.0" }
  }
  backend "s3" {
    bucket       = "acme-tf-state"
    key          = "network/prod.tfstate"
    region       = "us-east-1"
    use_lockfile = true   # S3-native locking (GA in Terraform 1.11); DynamoDB locking (dynamodb_table) is deprecated
    encrypt      = true
  }
}

variable "environment" {
  type = string
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "environment must be dev, staging or prod."
  }
}

locals {
  tags = { project = "acme", environment = var.environment, managed_by = "terraform" }
}
```
Pin provider versions and commit `.terraform.lock.hcl`; use typed variables with validation and descriptions; outputs for values other stacks need; `terraform fmt` and `terraform validate` always.

## 3. State

Remote state with locking and encryption, one state per environment and per blast radius (network, data, app); never edit state by hand. Useful commands: `terraform state list`, `state show`, `state mv` (or better, `moved` blocks, 1.1+), `state rm` (or `removed` blocks, 1.7+), `terraform import` or `import` blocks (1.5+) with `terraform plan -generate-config-out=generated.tf`, e.g.:
```hcl
import {
  to = aws_s3_bucket.assets
  id = "acme-assets"
}
``` Mark sensitive outputs `sensitive = true` (they're still stored in state in plaintext: protect the state bucket).

## 4. for_each vs count

Prefer `for_each` over a map or set for collections: resources are keyed by name, so removing one item doesn't shift and recreate the others (as `count` indexes do). Use `count` only for on/off toggles (`count = var.enabled ? 1 : 0`).

## 5. Modules

Small, purposeful modules with clear inputs/outputs; pin module versions (registry version or git `?ref=` tag); avoid deeply nested wrappers; don't hard-code providers in reusable modules (pass them in). Environments via separate root modules/directories (dev/, prod/) calling shared modules, or Terragrunt/workspaces if the team prefers; be explicit about which.

## 6. Refactoring without destroying

Renaming a resource or moving it into a module looks like destroy+create to Terraform. Use `moved { from = ..., to = ... }` blocks, and read the plan: any unexpected `-/+ destroy and then create replacement` on stateful resources (databases, buckets, volumes) is a stop sign. Protect critical resources with `lifecycle { prevent_destroy = true }` and provider-side deletion protection.

## 7. Workflow and CI

`fmt -check` → `validate` → `plan -out=tfplan` on pull requests (post the plan for review) → `apply tfplan` after merge, with the same plan file. Use OIDC federation from CI to the cloud instead of long-lived keys; least-privilege roles per environment; linters/scanners (tflint, Checkov/Trivy) in CI. Detect drift with scheduled plans.

## 8. Secrets

Don't put secrets in `.tf` files or `terraform.tfvars` committed to git; read them from a secrets manager via data sources or have the app read them at runtime; ephemeral resources (1.10+) and write-only arguments (1.11+) avoid storing some secrets in state.

## 9. Common errors

"Error acquiring the state lock" (someone else running, or a stale lock: confirm before `force-unlock`), "Provider produced inconsistent result" (provider bug/eventual consistency: retry, upgrade), cycles (break dependencies, use outputs), "Invalid for_each argument … includes keys derived from resource attributes that cannot be determined until apply" (use known values for keys), and version constraint conflicts (`terraform init -upgrade`).

## Output

HCL in the project's structure, formatted, with variables and outputs; the commands to run; a reading of the expected plan (what will be created/changed/destroyed); and warnings for any replacement of stateful resources.
