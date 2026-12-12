---
name: aws-cloud-basics
description: Help with Amazon Web Services fundamentals and common tasks, covering account security (root user, MFA, IAM Identity Center, least-privilege policies), cost control (budgets, free tier traps, cleanup), choosing services (EC2, Lambda, ECS/Fargate, S3, RDS, DynamoDB, CloudFront), networking basics (VPC, security groups), the AWS CLI, infrastructure as code (CloudFormation, CDK, Terraform), logs and monitoring (CloudWatch), and debugging access-denied errors. Use when someone is starting on AWS, deploying an app to AWS, writing IAM policies, or trying to reduce an AWS bill.
---

# AWS Cloud Basics

## 1. Secure the account first

- Root user: strong password, **MFA**, no access keys; use it only for the few tasks that require it.
- Day-to-day access via **IAM Identity Center** (SSO) or IAM users/roles with MFA; prefer roles and temporary credentials over long-lived access keys. Never commit keys to git; deactivate and delete any leaked key immediately, then check every region for unexpected resources (they often appear within minutes).
- Least privilege: start from AWS managed policies for exploration, then narrow to the actions and resources actually used. Turn on CloudTrail (Event history keeps 90 days of management events by default; create a trail for longer retention) and consider GuardDuty.

## 2. Cost control (do this on day one)

- **AWS Budgets** with email alerts at low thresholds (e.g. $5, $20) and Cost Anomaly Detection.
- Know free-tier limits and expiry; common surprise bills: NAT gateways, idle load balancers, every public IPv4 address, attached or idle (roughly $3.60/month each), large EBS volumes/snapshots, RDS instances left running, data transfer out, CloudWatch Logs retention, forgotten resources in other regions.
- Tag resources (project, owner, env); review Cost Explorer by service weekly; tear down experiments (CloudFormation/CDK/Terraform stacks make cleanup easy).

## 3. Choosing services

| Need | Typical choice |
|---|---|
| Static website / SPA | S3 + CloudFront (or Amplify Hosting) |
| API with spiky/low traffic | Lambda + API Gateway (or Lambda function URLs) |
| Containerized web app | ECS on Fargate (App Runner closed to new customers in April 2026) |
| Full control of a server | EC2 (with an Auto Scaling group for resilience) |
| Relational database | RDS / Aurora (Multi-AZ for production) |
| Key-value at scale | DynamoDB (design around access patterns) |
| Files/objects | S3 (Block Public Access on; lifecycle rules) |
| Queues/events | SQS, SNS, EventBridge |
Prefer managed services over self-managed when the team is small.

## 4. Networking basics

VPC with public subnets (load balancers) and private subnets (apps, databases); **security groups** as stateful firewalls (allow only needed ports from needed sources; never open SSH/RDP or databases to 0.0.0.0/0; use SSM Session Manager instead of SSH). Use VPC endpoints for S3/DynamoDB to avoid NAT costs where possible.

## 5. CLI and IaC

`aws configure sso` / `aws sso login`, `aws sts get-caller-identity` to confirm who you are, `--region` and `--profile` explicit in scripts. Infrastructure as code (CloudFormation, CDK, Terraform/OpenTofu) for anything beyond experiments: reviewable, repeatable, deletable. Use `--dry-run` where supported and plan/diff before apply.

## 6. Debugging

- **AccessDenied**: check the identity (`sts get-caller-identity`), the error's action and resource ARN, identity policy, resource policy (S3 bucket policy, KMS key policy), permission boundaries, SCPs in Organizations, and region. IAM Policy Simulator and CloudTrail events show what was evaluated.
- App errors: CloudWatch Logs (Lambda logs per function; ECS via the awslogs driver), metrics and alarms; X-Ray/OpenTelemetry for tracing.
- Connectivity: security group rules both sides, route tables, NACLs, whether the resource is in a private subnet, DNS.

## Safety

Confirm account and region before deleting anything; enable deletion protection on production databases and versioning on important S3 buckets; take snapshots before risky changes. Don't make S3 buckets public unless intended (use CloudFront with origin access control instead).

## Output

Step-by-step console or CLI instructions, least-privilege IAM policy JSON scoped to specific resources, IaC snippets, an estimated cost breakdown with assumptions (verify with the AWS Pricing Calculator), and cleanup steps.
