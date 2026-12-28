---
title: Web interface and API
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Console
disposition: adapt
current_owner: Amaru Light, web module and web app
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru serve", "env AMARU_LISTEN", "env AMARU_WEB_TOKEN", "route GET /api/health", "route GET /api/info", "route GET /{*path}", "setting DaemonSettings.web", "setting WebSettings.enabled", "setting WebSettings.listen"]
issues: ["amaru-light#161", "amaru-light#333", "amaru-light#381", "amaru-light#518"]
---

# Web interface and API

## What it does

Serves the page and the JSON API that people and the page use.

## Evidence

- [`src/web/mod.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/web/mod.rs)
- [`src/web/token.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/web/token.rs)
- [`src/web/assets.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/web/assets.rs)
- [`web/src/lib/api/client.ts`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/web/src/lib/api/client.ts)
- [`web/src/components/app/app-shell.tsx`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/web/src/components/app/app-shell.tsx)

## Current behavior

One binary serves both. One shared token protects the API; on an address other than loopback the daemon makes one if none is set. There are no user accounts. The page polls. The API has no version or specification.

## Rationale

The page and its design system are the base of the Runtime Console.

## Dependencies

All capabilities with a screen.

## Migration impact

The API becomes `openapi/runtime.yaml` under `/v1`; see [Route map](Route%20map.md). Old routes are not kept (ADR-0112). The page moves over screen by screen with a generated client. Local operators sign in (R1).

## Regression plan

Keep the web unit tests. Run the screenshot set against the new API's fixtures. Check that each operation of the contract is served.

## Acceptance gate

Every row of the route map is served or listed as dropped, and a browser without a session reads nothing.

## Progress

- Runtime has its own sign-in: a one-time code, sessions, tokens, and a check of `Host` and `Origin` ([amaru-light#707](https://github.com/amaru-oss/amaru-light/pull/707), [CI run](https://github.com/amaru-oss/amaru-light/actions/runs/52218147768)). See [Architecture of amaru-runtime](../08%20Engineering/amaru-runtime/architecture.md#sign-in).
- There is no page to sign in on yet, so the gate is not passed.
