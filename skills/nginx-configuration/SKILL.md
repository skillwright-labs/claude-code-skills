---
name: nginx-configuration
description: Write, review and debug nginx configurations, covering server blocks and location matching order, serving static sites and SPAs (try_files), reverse proxying to app servers (headers, WebSockets, timeouts, buffering), HTTPS with Let's Encrypt/certbot, HTTP to HTTPS redirects, security headers, gzip/brotli compression, caching static assets and proxy caching, rate limiting, load balancing upstreams, client body size limits, logging, testing and reloading safely, and diagnosing 502/504/403/404 errors. Use when someone is configuring nginx as a web server or reverse proxy, setting up HTTPS, or debugging an nginx error.
---

# nginx Configuration

## 1. Context

nginx version (`nginx -v`) and install method (distro package, official repo, Docker image), OS layout (`/etc/nginx/nginx.conf`, `conf.d/*.conf` or `sites-available`/`sites-enabled`), what sits behind it (Node, Python, PHP-FPM, containers), domain names, and the exact error plus the relevant lines of `error.log` (usually `/var/log/nginx/error.log`; in Docker, `docker logs`).

## 2. Safe workflow

Edit → `sudo nginx -t` (test config) → `sudo systemctl reload nginx` (graceful) → check logs. Keep configs in version control; `nginx -T` prints the full effective configuration including includes.

## 3. Reverse proxy with HTTPS (template)

On a fresh server the certificate files don't exist yet, so `nginx -t` fails: deploy only the port-80 block first, run `certbot --nginx` (or `certonly --webroot -w /var/www/html`), then add the 443 blocks.

```nginx
server {
    listen 80;
    listen [::]:80;
    server_name example.com www.example.com;
    return 301 https://example.com$request_uri;
}

server {
    listen 443 ssl;
    listen [::]:443 ssl;
    server_name www.example.com;   # certificate must cover www too
    ssl_certificate     /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;
    return 301 https://example.com$request_uri;
}

server {
    listen 443 ssl;
    listen [::]:443 ssl;
    http2 on;                      # nginx 1.25.1+; older: "listen 443 ssl http2;"
    server_name example.com;

    ssl_certificate     /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;

    client_max_body_size 20m;

    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header Upgrade $http_upgrade;       # WebSockets
        proxy_set_header Connection $connection_upgrade;
        proxy_read_timeout 60s;
    }
}
```
With this map in the `http` block:
```nginx
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}
```
The app must trust `X-Forwarded-*` headers only from the proxy. `add_header` directives in a `location` replace (not add to) those inherited from the server block: keep shared security headers in a snippet (e.g. `snippets/security-headers.conf`) and `include` it in any location that sets its own headers (nginx 1.29.3+ also offers `add_header_inherit merge;`).

## 4. Location matching

Order: exact `=` match, then the longest prefix match; if that prefix has `^~`, it's used; otherwise regex locations (`~`, `~*`) are checked in file order and the first match wins, falling back to the longest prefix. `proxy_pass http://app/;` with a trailing slash replaces the matched location prefix; without it, the original URI is passed through: a frequent cause of 404s.

## 5. Static sites and SPAs

```nginx
root /var/www/app/dist;
index index.html;
location / { try_files $uri $uri/ /index.html; }
location /assets/ {
    add_header Cache-Control "public, max-age=31536000, immutable" always;
    include snippets/security-headers.conf;   # otherwise HSTS etc. are dropped here
}
```
Use `root` vs. `alias` correctly (`alias` replaces the location path; with regex locations it needs care). Permissions: the nginx user needs execute permission on every parent directory and read on files (and SELinux contexts on RHEL-family systems).

## 6. HTTPS

`certbot --nginx -d example.com -d www.example.com` (or `certonly --webroot`), automatic renewal via the certbot timer (test with `certbot renew --dry-run`), modern TLS settings (TLS 1.2/1.3; Mozilla SSL Configuration Generator), and HSTS only once HTTPS works everywhere (add `includeSubDomains`/`preload` only deliberately).

## 7. Performance and protection

`gzip on` with appropriate `gzip_types` (brotli via module), `limit_req_zone`/`limit_req` for login and API endpoints, `limit_conn`, upstream blocks with `keepalive` for load balancing (`least_conn`, health via `max_fails`/`fail_timeout`), `proxy_cache` for cacheable responses, `sendfile on`, and sensible worker settings (`worker_processes auto`).

## 8. Diagnosing errors

| Error | Usual causes |
|---|---|
| 502 Bad Gateway | App not running, wrong port/socket, PHP-FPM socket path/permissions, SELinux blocking network connections (`httpd_can_network_connect`) |
| 504 Gateway Timeout | Slow upstream; raise `proxy_read_timeout` only after checking app performance |
| 413 Request Entity Too Large | `client_max_body_size` |
| 403 Forbidden | File permissions, missing index file with autoindex off, `deny` rules |
| 404 | Wrong `root`/`alias`, `proxy_pass` trailing slash, location precedence |
| Redirect loop | App also redirects to HTTPS without seeing `X-Forwarded-Proto`, or CDN/proxy in "flexible" SSL mode |
Read `error.log` first; it usually names the exact cause.

## Output

Complete server blocks with comments, the exact commands to test and reload, explanation of location precedence where relevant, and a diagnosis with the log lines to check.
