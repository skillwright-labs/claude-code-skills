---
name: web-auth-oauth
description: Design and implement authentication and authorization for web and mobile apps securely, covering choosing between a managed provider (Auth0, Clerk, Supabase Auth, Firebase Auth, Cognito, Keycloak) and a framework library, password storage (Argon2id, bcrypt), sessions vs. tokens (cookie sessions, JWTs and their pitfalls, refresh tokens), cookie security flags and CSRF, OAuth 2.0 and OpenID Connect flows (authorization code with PKCE; why implicit and password grants are deprecated), social login, passkeys and WebAuthn, multi-factor authentication, password reset and email verification flows, account lockout and rate limiting, role- and attribute-based authorization, API keys for machine clients, logout and session revocation, and common vulnerabilities. Use when someone is adding login to an app, implementing OAuth or social sign-in, choosing JWT vs sessions, adding MFA or passkeys, or reviewing auth code for security.
---

# Web Authentication and OAuth

## 1. Context

App type (server-rendered web, SPA + API, mobile, B2B SaaS with SSO needs), framework, users (consumers, employees, enterprise customers), compliance needs, existing auth, and threats of concern.

**Default advice**: don't roll your own crypto or protocol implementations. Use a managed identity provider or a mature framework library (e.g. Django auth, Rails' authentication generator/Devise, ASP.NET Identity, Auth.js/NextAuth, Lucia-style patterns, Spring Security), and focus on correct configuration.

## 2. Passwords (if you store them)

Hash with **Argon2id** (or bcrypt/scrypt) with appropriate cost settings; never encrypt or plain-hash (SHA-256) passwords. Minimum length 15 when the password is the only factor (8 if used with MFA) and allow at least 64 characters (NIST SP 800-63B-4; no forced composition rules or periodic resets), check against breached-password lists, rate-limit attempts, and don't reveal whether an email exists in login or reset responses.

## 3. Sessions vs. tokens

- **Server sessions with cookies** (session ID in a cookie, data server-side): simplest and most secure default for web apps; easy revocation.
- **JWT access tokens**: useful for stateless APIs and microservices; keep them short-lived (minutes), validate signature, `exp`, `iss`, `aud`, and algorithm (reject `none`, pin expected algorithms); store refresh tokens securely and rotate them (detect reuse); revocation is harder.
- In browsers, avoid storing tokens in `localStorage` (XSS can steal them); prefer HttpOnly cookies, or a backend-for-frontend (BFF) pattern for SPAs.

## 4. Cookies and CSRF

Cookie flags: `HttpOnly`, `Secure`, `SameSite=Lax` (or `Strict`), narrow `Path`, `__Host-` prefix where possible. CSRF protection for state-changing requests when using cookies (framework CSRF tokens; SameSite helps but isn't a complete defense in all cases). Regenerate the session ID on login and privilege changes (prevents session fixation).

## 5. OAuth 2.0 and OpenID Connect

- **OAuth 2.0** is for delegated authorization (access to APIs); **OIDC** adds identity (ID tokens) for login.
- Use the **authorization code flow with PKCE** for all clients (web, SPA, mobile); the implicit flow and resource owner password grant are deprecated by the OAuth 2.0 Security BCP (RFC 9700) and omitted from the OAuth 2.1 draft.
- Validate `state` (CSRF) and `nonce` (replay), exact redirect URI matching, use the provider's discovery document and JWKS for key rotation, request minimal scopes, and keep client secrets server-side only (public clients like SPAs/mobile use PKCE without secrets).
- Social login: link accounts by verified email carefully (account takeover risk if a provider doesn't verify emails).
- Enterprise SSO: SAML or OIDC via a provider; SCIM for user provisioning.

## 6. Passkeys and MFA

**Passkeys (WebAuthn/FIDO2)**: phishing-resistant, passwordless; use a well-maintained library (e.g. SimpleWebAuthn) or provider support; offer as primary or second factor with recovery options. MFA options ranked by strength: passkeys/security keys > authenticator app TOTP > push with number matching > SMS (vulnerable to SIM swap, still better than nothing). Provide backup codes; require MFA for admins.

## 7. Account flows

- **Email verification**: signed, single-use, expiring tokens.
- **Password reset**: random single-use token stored hashed, short expiry (e.g. 15–60 minutes), generic responses, invalidate other sessions after reset, notify the user.
- **Lockout and rate limiting**: per account and per IP with backoff (avoid permanent lockouts that enable denial of service); CAPTCHA or proof-of-work only after suspicious patterns.
- **Logout**: destroy the server session, revoke refresh tokens, clear cookies; "log out of all devices".

## 8. Authorization

Check permissions on the server for every request (never rely on hidden UI); default deny; role-based (RBAC) for simple apps, attribute/relationship-based (ABAC/ReBAC, e.g. OpenFGA, Cedar, Oso) for complex sharing; always scope queries by tenant/owner to prevent **IDOR** (users accessing others' records by changing IDs); write tests for authorization rules.

## 9. Machine clients

API keys: random, long, shown once, stored hashed, scoped, revocable, with prefixes for identification and secret scanning. OAuth client credentials for service-to-service. mTLS or workload identity in cloud environments.

## 10. Common vulnerabilities checklist

Missing server-side authorization (IDOR), JWT `alg` confusion or unverified tokens, tokens in URLs or logs, open redirects in login flows, missing rate limits, user enumeration, weak reset tokens, sessions not invalidated after password change, CSRF on state changes, XSS leading to token theft, insecure "remember me", and secrets committed to repos. See OWASP ASVS and the OWASP Authentication and Session Management cheat sheets.

## Output

A recommended architecture (provider vs. library, sessions vs. tokens) with reasons, flow diagrams in text, configuration and code snippets for their framework, cookie/CSRF settings, OAuth/OIDC parameters to validate, MFA/passkey plan, account flow designs, authorization model, and a security review checklist.
