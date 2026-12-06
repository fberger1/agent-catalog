---
name: paperclip-deployment
description: >
  Deploy, migrate, and operate Paperclip instances across local_trusted,
  authenticated/private (Tailscale, VPN, LAN), and authenticated/public cloud
  environments (Docker, AWS ECS Fargate, Postgres, S3 storage, secrets vaults,
  backups, and restart hygiene), with verbatim upstream docs in references/.
  Use when deploying Paperclip to a server or cloud, migrating a local instance
  to private or public hosting, configuring auth/bind/secrets/storage/Postgres,
  or planning restarts and backups. Do not use for agent heartbeat behavior
  (see paperclip-agent-contract), board governance workflows (see
  paperclip-board-contract), or authoring company packages (see company-creator).
license: MIT
metadata:
  version: "0.1.0"
  tags: "paperclip, deployment, operations, cloud"
---

# Paperclip Deployment

Paperclip uses one auth stack across three deployment profiles—`local_trusted`, `authenticated` + `private`, and `authenticated` + `public`—with network reachability configured separately via `server.bind` (`loopback`, `lan`, `tailnet`, `custom`). Verbatim upstream deployment guides and specifications live in `references/` (provenance in `references/SOURCES.json`, rules in `web-reference-sources`).

## Rules

1. **Read the matching reference before proposing or changing deployment config.** Use the lookup table below rather than guessing env vars, bind flags, or bootstrap flows.
2. **Never expose `local_trusted` beyond loopback.** Any server reachable over LAN, Tailscale/VPN, or the public internet must run in `authenticated` mode (`private` or `public`).
3. **Treat `authenticated/public` as internet-hardened by default.** Require an explicit `PAPERCLIP_PUBLIC_URL`, HTTPS/TLS termination (reverse proxy or ALB), external PostgreSQL (`DATABASE_URL`), S3-compatible storage (or durable shared storage) for attachments/run logs, strict secrets handling or a hosted secret vault, and high-entropy bootstrap-invite admin setup (browser first-admin claim is intentionally disabled in `public`).
4. **Separate private-network access from public exposure.** For team access over Tailscale/VPN/LAN without exposing Paperclip to the public internet, use `authenticated` + `private` with `bind: tailnet` or `lan` and register custom hostnames with `paperclipai allowed-hostname`.
5. **Migrate local instances cleanly—never copy raw secrets blindly.**
   - *In-place mode switch (`local_trusted` → `authenticated`):* reconfigure via `paperclipai configure --section server` and complete the one-time `/board-claim/<token>?code=<code>` flow to promote the real admin and demote the implicit local board user.
   - *Fresh cloud instance migration:* export portable company packages (`company-creator` / `paperclip-board-contract`) and list required secret declarations (`paperclipai secrets declarations --company-id <id> --kind secret`), then populate or link secrets in the target instance's vault before import.
6. **Protect in-flight agent runs during deploys and restarts.** Control-plane restarts hard-kill active heartbeat runs (`process_lost`). Batch changes, inspect active runs before restarting, and follow `references/dev-plane-restart-hygiene.md`.
7. **Verify backups and restores before trusting production state.** Configure external Postgres or scheduled logical backups and run a verified restore check before onboarding real workloads (`references/database-backups.md`).
8. **Never edit files in `references/`.** They are verbatim upstream copies. Record hosting topology decisions and project-specific deviations via `record-design-decision`.
9. **Confirm against your target Paperclip version.** Run `paperclipai doctor` and inspect health metadata before relying on evolving flags or environment variables.

## Deployment Modes at a Glance

| Mode | Exposure | Bind (typical) | First-admin bootstrap | Typical use |
|---|---|---|---|---|
| `local_trusted` | n/a | `loopback` | Implicit local board user (no login) | Single-operator local workstation |
| `authenticated` | `private` | `tailnet`, `lan`, or `loopback` | Browser claim (trusted network) or bootstrap invite | Private team server over Tailscale, VPN, or corporate LAN |
| `authenticated` | `public` | `loopback` behind reverse proxy / ALB | High-entropy bootstrap invite only (browser claim disabled) | Internet-facing cloud deployment with HTTPS |

## Which reference to read

| Deployment area | Read in `references/` |
|---|---|
| Choosing a mode (`local_trusted` vs. `authenticated/private` vs. `authenticated/public`) | `overview.md`, `deployment-modes.md` |
| Deep auth, bind, board-claim, first-admin bootstrap, and Cloud sign-in contract | `deployment-modes-spec.md` |
| Private network / Tailscale access, `allowed-hostname`, `--bind tailnet` | `tailscale-private-access.md` |
| Docker Compose quickstart, container persistence, local adapter CLIs in Docker | `docker.md` |
| Production Docker builds, `ghcr.io` standard images, authenticated Compose, runner packs | `docker-advanced.md` |
| Public cloud reference architecture (AWS ECS Fargate, RDS Postgres 17, EFS, ALB/HTTPS) | `aws-ecs.md` |
| PostgreSQL options (embedded vs. Docker vs. managed hosted DB) | `database.md` |
| Automatic logical database backups and verified restore procedure | `database-backups.md` |
| Local disk vs. S3-compatible object storage (attachments, run logs, provider traces) | `storage.md` |
| Master key encryption, strict mode, provider vaults, external refs, portable secret declarations | `secrets.md` |
| Hosted AWS Secrets Manager provider contract (IAM/KMS scoping, rotation, incident runbooks) | `secrets-aws-provider.md` |
| Full server, auth, runner, storage, and database environment variable reference | `environment-variables.md` |
| Safe deploys and control-plane restarts without killing in-flight heartbeat runs | `dev-plane-restart-hygiene.md` |

## Pre-Cutover Checklist (Local → Private or Public Cloud)

- [ ] **Mode & exposure:** `authenticated` + `private` (Tailscale/VPN/LAN) or `authenticated` + `public` (internet-facing) explicitly configured; `paperclipai doctor` passes.
- [ ] **TLS & URL:** Public deployments terminate HTTPS and set an explicit `PAPERCLIP_PUBLIC_URL`; private deployments restrict reachability (`tailnet`/VPN/firewall) and allowlist expected hostnames.
- [ ] **Admin bootstrap & signups:** First instance admin claimed via the approved path (bootstrap invite for `public`), and unauthorized signups restricted if not public self-serve.
- [ ] **Database & backups:** External/managed PostgreSQL configured via `DATABASE_URL` (for production), automated backups enabled, and restore tested.
- [ ] **Storage:** Persistent volume or S3-compatible bucket configured for attachments, run logs, and provider traces.
- [ ] **Secrets:** `BETTER_AUTH_SECRET` and master key / cloud secret vault configured with least-privilege IAM/KMS; portable `secrets declarations` migrated cleanly.
- [ ] **Security sign-off:** Run `secure-code-and-config-review` (and `threat-modeling` / `privacy-impact-assessment` when moving to public cloud or handling personal data).
- [ ] **Day-2 restart hygiene:** Confirm active-run check and batched deploy window before restarting a live shared instance.
