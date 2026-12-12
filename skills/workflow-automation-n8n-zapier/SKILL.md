---
name: workflow-automation-n8n-zapier
description: Design and build no-code and low-code business automations with n8n, Zapier and Make, covering choosing a platform, triggers and actions, mapping fields, filters and branching, webhooks, calling APIs with HTTP requests and authentication, handling pagination and rate limits, transforming data with code steps, error handling and retries, deduplication and idempotency, testing, monitoring, costs (tasks/operations/executions), security of credentials, and when to switch to custom code. Use when someone wants to automate a business process between apps, build or debug a Zap, n8n workflow or Make scenario, or connect an API without writing a full app.
---

# Workflow Automation (n8n, Zapier, Make)

## 1. Map the process first

Trigger (what starts it), inputs, each step and decision, outputs, who's notified, volume (runs per day/month), and what happens on failure. Write it as a numbered list before building. Automate a stable, repeated process; fix a broken process before automating it.

## 2. Choosing a platform

| Need | Good fit |
|---|---|
| Simplest setup, huge app catalogue, non-technical team | Zapier |
| Visual complex branching and data transformation at lower cost per operation | Make |
| Self-hosting, data control, code steps, heavy volume, AI agent workflows | n8n (self-hosted or cloud) |
Pricing models differ (Zapier counts tasks, Make counts operations/credits, n8n cloud counts workflow executions; self-hosted n8n has infrastructure costs): estimate monthly volume × steps and check current plans. Check n8n's licence terms (fair-code, Sustainable Use License) if offering it to clients commercially.

## 3. Building blocks

- **Triggers**: app events (often polling every few minutes on lower plans), schedules, or **webhooks** (instant; secure them with a secret header or signature check).
- **Actions**: create/update records, send messages, call AI models.
- **Filters and routers/paths/IF/Switch** for branching; **iterators/loops** for line items; **aggregators** to combine.
- **Data mapping**: map fields explicitly, format dates/numbers/phone numbers consistently, handle empty values.
- **HTTP request** steps for any API without a native integration: method, URL, headers, auth (API key, OAuth2, bearer token stored in the platform's credential store), JSON body; read the API docs for pagination (cursor/page) and rate limits (respect `Retry-After`, add delays or batch).
- **Code steps** (JavaScript in Zapier/n8n; Python in Zapier and n8n) for transformations that would take many no-code steps (Zapier code steps can't install packages and have time/memory limits: no pandas there).

## 4. Reliability

- **Idempotency/deduplication**: store a unique ID (order ID, email + date) in a lookup table or data store and skip if already processed, so retries and duplicate webhooks don't create duplicates.
- **Error handling**: error workflows (n8n), error handlers/routes (Make), and Zapier's error notifications and autoreplay settings; send failures to a channel with the input data; retries with backoff for transient errors.
- **Upserts** (find-or-create) rather than blind creates.
- **Testing**: test with realistic sample data including edge cases (missing fields, special characters, large payloads, duplicate events); use a staging copy of sheets/CRMs.
- **Monitoring**: run history, alerts on failure, a weekly check of volumes and costs; document each workflow (purpose, owner, trigger, systems touched).

## 5. Security and privacy

Least-privilege API keys and dedicated integration accounts, credentials only in the platform's credential store (never pasted into steps or shared screenshots), restrict who can edit workflows, be careful sending personal data to AI steps or third-party apps (check data processing terms), and validate webhook signatures.

## 6. When to move to code

Very high volume, complex logic that's hard to test visually, strict latency, or when costs per task exceed a small service's hosting cost: consider a serverless function or small app, keeping the automation platform for glue.

## Example: new Stripe payment → CRM + Slack

1. Trigger: webhook for `checkout.session.completed` (verify the signature) or the native Stripe trigger.
2. Dedupe on the Stripe event ID (or session ID); check `payment_status == 'paid'` and also handle `checkout.session.async_payment_succeeded` for delayed methods like bank debits. Amounts (`amount_total`) are in cents.
3. Find-or-create the contact in the CRM by email; update lifetime value.
4. If amount ≥ threshold → post to #sales in Slack with customer and amount.
5. On error → notify #ops with the payload ID; don't drop the event.

## Output

A numbered workflow design, platform recommendation with estimated monthly volume, step-by-step build instructions for the chosen tool (field mappings, filters, HTTP settings, code-step snippets), an error-handling and dedupe plan, and a test checklist.
