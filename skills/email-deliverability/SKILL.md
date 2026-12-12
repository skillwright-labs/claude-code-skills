---
name: email-deliverability
description: Get email into inboxes instead of spam for businesses, newsletters and apps, covering authentication (SPF, DKIM, DMARC records with examples, alignment, rolling DMARC from p=none to quarantine/reject, reading DMARC reports), Gmail and Yahoo bulk sender requirements (authentication, one-click unsubscribe, spam rate under 0.3%), separating transactional and marketing mail (subdomains, IP and domain reputation), choosing an email service provider, list hygiene (double opt-in, removing bounces and inactive subscribers, no purchased lists), content and formatting factors, warming up new domains, monitoring (Google Postmaster Tools, Microsoft SNDS, blocklists), BIMI, and troubleshooting emails going to spam or bouncing. Use when someone's emails land in spam, they're setting up a domain for sending, configuring SPF/DKIM/DMARC, preparing for bulk sending rules, or diagnosing bounces.
---

# Email Deliverability

## 1. Context

Sending domain, email service providers in use (Google Workspace, Microsoft 365, Mailchimp, SendGrid, Postmark, Amazon SES, Resend, Substack, etc.), volume per day, type (transactional, marketing, cold outreach), current DNS records, where mail lands (spam at Gmail? Outlook?), bounce messages, and how the list was built.

## 2. Authentication (non-negotiable)

- **SPF** (one TXT record at the domain listing authorized senders):
  ```
  v=spf1 include:_spf.google.com include:sendgrid.net ~all
  ```
  Only **one** SPF record per domain; stay under the **10 DNS lookup** limit (includes count); use `~all` (softfail) or `-all`.
- **DKIM**: each sending service gives you a selector record (TXT or CNAME) like `s1._domainkey.example.com`; enable signing with your domain (not the provider's default domain); 2048-bit keys.
- **DMARC** (TXT at `_dmarc.example.com`):
  ```
  v=DMARC1; p=none; rua=mailto:dmarc@example.com; adkim=r; aspf=r
  ```
  DMARC passes when SPF or DKIM passes **and aligns** with the visible From domain. Start with `p=none` and monitor aggregate reports (use a DMARC report analyzer), fix unauthenticated legitimate sources, then move to `p=quarantine` (optionally with the `t=y` testing flag; `pct` was removed when DMARC became RFC 9989) and eventually `p=reject`.
- Check with tools like MXToolbox, dmarcian, or by viewing message headers ("Show original" in Gmail shows SPF/DKIM/DMARC results).

## 3. Bulk sender requirements (Gmail and Yahoo, since 2024; Microsoft Outlook added similar rules in 2025)

For senders of roughly 5,000+ messages a day to their users: SPF **and** DKIM, DMARC policy (at least `p=none`) with alignment, valid forward and reverse DNS for sending IPs, TLS, **one-click unsubscribe** (RFC 8058 `List-Unsubscribe` and `List-Unsubscribe-Post` headers) for marketing mail with unsubscribes honored within 2 days, and a user-reported **spam rate below 0.3%** (aim for under 0.1%) in Google Postmaster Tools. All senders should authenticate regardless of volume.

## 4. Separate streams

Use different subdomains (e.g. `mail.example.com` for marketing, `notify.example.com` for transactional) and ideally different providers or IP pools, so marketing complaints don't hurt password resets and receipts. Keep the root domain's reputation clean.

## 5. List quality (the biggest factor after authentication)

- Opt-in only; **double opt-in** for newsletters; never buy or rent lists; be clear at signup about what they'll receive.
- Remove hard bounces immediately; suppress repeated soft bounces; remove or re-engage inactive subscribers (e.g. no opens/clicks in 3–6 months, noting Apple Mail Privacy Protection inflates opens).
- Watch for spam traps (old or typo addresses); use confirmation and validation at signup.
- Make unsubscribing easy (it's better than a spam complaint).
- Cold outreach: low volumes, highly targeted, from a separate domain, legal compliance (CAN-SPAM in the US: physical address and opt-out; GDPR/PECR in EU/UK are stricter for marketing to individuals).

## 6. Content and sending behavior

Consistent From name and address; clear subject lines without deceptive tactics; a reasonable text-to-image ratio and a plain-text alternative; avoid URL shorteners and links to low-reputation domains; working links; consistent sending volume (avoid sudden spikes); send what people expect when they expect it. Content matters less than reputation and engagement, but spammy patterns still hurt.

## 7. Warming up

New domains/IPs have no reputation: start with small volumes to your most engaged recipients and increase gradually over several weeks (e.g. doubling every few days while monitoring complaints and bounces). Shared IP pools at ESPs are often better than a dedicated IP for low volume.

## 8. Monitoring

Google Postmaster Tools (spam rate, domain reputation, authentication), Microsoft SNDS and JMRP for Outlook, ESP dashboards (bounces, complaints), DMARC reports, blocklist checks (Spamhaus, etc.), and seed/inbox-placement tests for important campaigns.

## 9. BIMI (optional)

Displays your logo in supporting inboxes; requires DMARC enforcement (quarantine or reject) and an SVG logo, usually with a Verified Mark Certificate (VMC) or Common Mark Certificate (CMC), which cost money.

## 10. Troubleshooting

- **Landing in spam at Gmail**: check authentication and alignment in headers, Postmaster Tools reputation and spam rate, recent list changes, and engagement.
- **Bounces**: read the SMTP code and message (5.7.x often means policy/authentication rejection; 5.1.1 unknown user; 4.x temporary); fix the specific cause.
- **SPF permerror**: too many lookups or multiple SPF records: flatten or consolidate.
- **DMARC failures for legitimate mail**: a service sending as your domain without DKIM alignment: configure custom DKIM for it.
- **Blocklisted**: identify the cause (compromised account, bad list), fix it, then request delisting.
- **Forwarding breaks SPF**: rely on DKIM alignment (and ARC at receivers).

## Output

Correct SPF/DKIM/DMARC records for their providers, a DMARC rollout plan, a bulk-sender compliance checklist, stream separation design, list hygiene rules, warm-up schedule, monitoring setup, and a diagnosis of their spam or bounce problem with fixes.
