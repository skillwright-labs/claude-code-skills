---
name: docker-containers
description: Containerize and run applications with Docker and Docker Compose, covering writing efficient and secure Dockerfiles (multi-stage builds, caching, non-root users, small images), .dockerignore, Compose for local stacks with databases, volumes and networking, environment variables and secrets, health checks, debugging containers that exit or can't connect, and preparing images for deployment. Use when someone wants to dockerize an app, fix a Dockerfile or docker-compose.yml, or debug container problems.
---

# Docker Containers

## 1. Look first

Language/runtime and version, how the app is built and started today, ports, files it writes, services it needs (database, cache, queue), and where it will run (local dev, CI, a cloud service, Kubernetes). Check for an existing `Dockerfile`, `compose.yaml`/`docker-compose.yml` and `.dockerignore`.

## 2. Dockerfile essentials

```dockerfile
# syntax=docker/dockerfile:1
FROM node:22-slim AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev

FROM node:22-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:22-slim
WORKDIR /app
ENV NODE_ENV=production
COPY --from=deps /app/node_modules ./node_modules
COPY --from=build /app/dist ./dist
COPY package.json ./
USER node
EXPOSE 3000
CMD ["node", "dist/server.js"]
```
Take the real build output and start command from the project (e.g. `package.json` scripts); for Next.js use `output: 'standalone'` and run `node server.js` from `.next/standalone`.

Rules that apply to any language:
- **Pin base images** to a version tag (or digest for reproducibility); prefer slim/distroless/alpine variants, but test alpine (musl) with native dependencies.
- **Order for caching**: copy dependency manifests and install before copying source code.
- **Multi-stage builds** keep compilers and dev dependencies out of the final image.
- **Non-root user** in the final stage; no secrets in the image (no `COPY .env`, no `ARG`/`ENV` with tokens; use BuildKit secret mounts for build-time secrets: `docker build --secret id=npm_token,src=.npm_token .` and in the Dockerfile `RUN --mount=type=secret,id=npm_token NPM_TOKEN=$(cat /run/secrets/npm_token) npm ci`).
- Exec-form `CMD ["..."]` so the process gets signals (graceful shutdown); one main process per container.
- `.dockerignore`: `.git`, `node_modules`, build output, `.env*`, logs, local data.
- Python: `python:3.x-slim`, `pip install --no-cache-dir -r requirements.txt`, `PYTHONUNBUFFERED=1`. Go/Rust: build static binaries and copy into `distroless` or `scratch`.

## 3. Compose for local stacks

```yaml
services:
  app:
    build: .
    ports: ["3000:3000"]
    env_file: .env
    environment:
      DATABASE_URL: postgres://app:app@db:5432/app
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:17
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: app
      POSTGRES_DB: app
    volumes: [pgdata:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app"]
      interval: 5s
      retries: 10
volumes:
  pgdata:
```
On `postgres:18`+ mount the volume at `/var/lib/postgresql` instead. Services reach each other by **service name** (`db`), not `localhost`. Use named volumes for data, bind mounts for live code reload in development. `docker compose up -d --build`, `docker compose logs -f app`, `docker compose down` (add `-v` only when you intend to delete data volumes).

## 4. Debugging

- Container exits immediately: `docker logs <container>`; check that the command runs in the foreground and the entry file exists in the image (`docker run --rm -it <image> sh` to look around).
- "Connection refused" between containers: wrong host (use the service name), the app listening on `127.0.0.1` instead of `0.0.0.0`, or the dependency isn't ready (health checks + retries).
- Can't reach from the host: port mapping `host:container`, app bound to `0.0.0.0`.
- Permission errors on volumes: user ID mismatch between container user and mounted files.
- Huge images: `docker history <image>`, check `.dockerignore`, multi-stage, clean package caches in the same `RUN` layer.
- Apple Silicon/ARM vs. amd64: `docker buildx build --platform linux/amd64,linux/arm64 -t <registry>/<image>:<tag> --push .` for multi-arch images (the default builder can't load multi-platform images locally without the containerd image store).

## 5. Before deploying

Scan images (`docker scout cves`, Trivy), set resource limits, add a `HEALTHCHECK` or the platform's health probe (slim images have no curl/wget; for Node: `HEALTHCHECK CMD node -e "fetch('http://localhost:3000/health').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"`), log to stdout/stderr, configure via environment variables, tag images with versions (not only `latest`), and push to a registry the platform can pull from.

## Output

The Dockerfile, `.dockerignore`, and compose file adapted to the project, the commands to build and run, and how to verify (health endpoint, logs).
