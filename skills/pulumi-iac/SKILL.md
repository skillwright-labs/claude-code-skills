---
name: pulumi-iac
description: Write and operate infrastructure as code with Pulumi in TypeScript, Python, Go or C#, covering projects and stacks, configuration and secrets (pulumi config set --secret, ESC environments), resources, inputs and outputs (apply, all, interpolate), component resources for reuse, stack references, providers and explicit provider instances, preview/up/refresh/destroy workflow, state backends (Pulumi Cloud, S3, Azure Blob, GCS, local), importing existing resources, aliases and protect for safe refactors, policy as code, testing, CI/CD and Automation API, migrating from Terraform, and common errors. Use when someone is writing Pulumi programs, structuring stacks, debugging Output values, refactoring without replacing resources, or choosing between Pulumi and Terraform.
---

# Pulumi Infrastructure as Code

## 1. Context

Language and Pulumi CLI version, cloud(s) and providers, state backend, stacks (dev/staging/prod), team workflow (CI, reviews), and the failing `pulumi preview`/`pulumi up` output in full (especially lines marked `+`, `-`, `~`, `+-` replace).

## 2. Core model

A **project** (Pulumi.yaml) contains a program; each **stack** is an instance of it with its own config and state (`Pulumi.<stack>.yaml`). Resources declare desired state; the engine diffs against state and calls providers. `pulumi preview` before every `pulumi up`; in CI, run preview on PRs and up on merge.

## 3. Inputs and outputs (the most common confusion)

Resource properties are `Output<T>`: values known only after deployment. You can't use them as plain strings.
```typescript
import * as pulumi from "@pulumi/pulumi";
import * as aws from "@pulumi/aws";

const cfg = new pulumi.Config();
const env = pulumi.getStack();

const bucket = new aws.s3.Bucket(`assets-${env}`, {
  tags: { env, managedBy: "pulumi" },
});

// Wrong: `${bucket.bucket}` inside a normal template string prints an Output placeholder message
// Right:
export const bucketUrl = pulumi.interpolate`s3://${bucket.bucket}`;
const distributionArn = cfg.require("distributionArn");  // or distribution.arn from a CloudFront resource
const policyJson = pulumi.all([bucket.arn, distributionArn]).apply(([arn, distArn]) =>
  JSON.stringify({
    Version: "2012-10-17",
    Statement: [{ Effect: "Allow", Principal: { Service: "cloudfront.amazonaws.com" },
                  Action: "s3:GetObject", Resource: `${arn}/*`,
                  Condition: { StringEquals: { "AWS:SourceArn": distArn } } }],  // only this distribution
  })
);
new aws.s3.BucketPolicy(`assets-${env}-policy`, { bucket: bucket.id, policy: policyJson });
```
Create resources at the top level or in components, not inside `apply` callbacks (they won't show in previews reliably). Export stack outputs with `export` (TS) or `pulumi.export` (Python). AWS provider v7 renamed `BucketV2` and the other `*V2` S3 resources back to `Bucket` etc.; check names for your provider version.

## 4. Config and secrets

`pulumi config set region us-east-1`, `pulumi config set --secret dbPassword` (encrypted in the stack file), read with `cfg.require`/`cfg.requireSecret`; secrets stay encrypted in state and are masked in output. Pulumi ESC environments centralize secrets/config across stacks and can fetch dynamic cloud credentials via OIDC.

## 5. Structure and reuse

`ComponentResource` classes group resources into reusable units (pass `{ parent: this }` to children and call `registerOutputs`); separate stacks by lifecycle (network, data, apps) and connect with `StackReference`; explicit provider instances for multi-region or multi-account (`new aws.Provider("eu", { region: "eu-west-1" })` passed via `{ provider }`).

## 6. Safe refactoring

Renaming a resource or moving it into a component changes its URN, which means delete + create. Prevent with `aliases` (old name/parent), use `protect: true` on critical resources (databases), `retainOnDelete` when removing from code without deleting in the cloud, and `deleteBeforeReplace`/`replaceOnChanges` deliberately. Import existing resources with `pulumi import` or the `import` resource option, then make code match until preview shows no changes.

## 7. State and drift

Backends: Pulumi Cloud (default; history, RBAC, deployments), or self-managed (`pulumi login s3://bucket`, azblob, gs, local file). `pulumi refresh` syncs state with real infrastructure (review the diff); `pulumi stack export/import` for state surgery (back up first); `pulumi cancel` for stuck updates on Pulumi Cloud; pending operations after interruptions must be resolved before the next update.

## 8. Testing, policy and automation

Unit tests with mocks (`pulumi.runtime.setMocks`), property tests via policy packs (CrossGuard: e.g. no public buckets, required tags), integration tests deploying ephemeral stacks, the Automation API to drive Pulumi from code (platform tooling, self-service), and review apps via Pulumi Deployments or CI.

## 9. Pulumi vs. Terraform

Pulumi: general-purpose languages (loops, functions, packages, IDE types, testing), same provider ecosystem (many providers bridged from Terraform), Automation API. Terraform/OpenTofu: HCL, larger community, more existing modules and hiring familiarity. Migration: `pulumi convert --from terraform --language typescript` for code, and `pulumi import --from terraform <tfstate>` for existing resources; tf2pulumi-style conversions need review.

## 10. Common errors

- Output printed as text warning ("Calling [toString] on an [Output<T>] is not supported"): use `interpolate`/`apply`.
- Unexpected replacements (`+-`): changed immutable property, renamed resource, or changed parent: add aliases or revert.
- `resource … already exists`: created outside Pulumi; import it.
- `the stack is currently locked` / `conflict`: another update running or a stale lock; investigate before `pulumi cancel`.
- Provider credential errors: check environment variables/OIDC and the provider instance in use.
- `pending operations` after a crash: `pulumi refresh --clear-pending-creates` (check the cloud for orphaned resources first); `pulumi state delete/unprotect/move` for targeted fixes; export/import only as a last resort.

## Output

Pulumi programs in the user's language with correct Output handling, stack/config layout, components and stack references, safe refactoring steps with aliases, CI workflows, policy examples, and diagnosis of preview/up errors.
