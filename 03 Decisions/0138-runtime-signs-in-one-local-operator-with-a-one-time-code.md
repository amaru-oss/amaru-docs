---
title: Runtime signs in one local operator with a one-time code
type: adr
status: accepted
owner: Runtime
products: ["contracts", "experience", "runtime"]
date: 2026-12-27
deciders: Claude Code under the product owner's delegation
---

# 0138. Runtime signs in one local operator with a one-time code

## Context

Runtime can start work and holds credentials, so a page in another tab, another user of the machine or someone on the network must not reach it. Amaru Light has one shared token, which ends up in browser storage.

[ADR-0034](0034-local-web-client-authentication-with-launch-code-and-cookie.md) solves this for a Platform on the same machine as the browser: it binds loopback only and opens a URL with a code. Runtime keeps its own way to sign in ([reconciliation](ADR_RECONCILIATION.md)). It often runs in a container or on a home server without a browser, so it cannot open one, and it can listen on more than loopback.

## Decision

1. An installation has **one local operator**. There are no names, passwords or roles; those belong to the Platform.
2. **A one-time code signs in.** It has 100 random bits, works once, and ends after 15 minutes. Runtime prints one at the start when nobody has signed in yet. Later, `amaru-runtime sign-in` prints one for whoever can write to the state folder, also inside a container.
3. The state folder has only the hash of the code, in a file for its owner. Making a new code replaces the old one.
4. **A browser gets a session:** a cookie that is host-only, `HttpOnly`, `SameSite=Strict` and `Path=/`, and `Secure` when the page came over HTTPS. It ends after 30 days and is not renewed. A request that is not a GET also needs the CSRF token of the session.
5. **A script gets a token** with a name and, if wanted, an end. Its value is shown once. Only a browser session makes tokens: a leaked token must not make one that outlives it.
6. The database has only SHA-256 hashes of session credentials and token values. Both are random with 256 bits, so a slow hash adds nothing.
7. **Every request is checked before its operation:**
   - `Host` must be `localhost`, an IP address, or a name in the setting `names`. A page that points its own name at Runtime (DNS rebinding) cannot send an IP address there.
   - An `Origin`, when there is one, must have the same host and port as `Host`. This is for all methods and also for WebSocket.
   - Every operation needs a session or token, except those that the contract opens with `security: []`. That includes paths that do not exist, so an answer does not tell a stranger what does.
8. Ten wrong codes within a minute stop sign-in for the rest of it, for everyone. Behind a proxy Runtime cannot tell callers apart, and 100 bits do not need a stricter limit.
9. **Each request that is not a GET is recorded** with its caller, operation, path, status and time, without its body.
10. For [ADR-0058](0058-command-idempotency-conflicts-and-retention.md) all sessions are one caller, the operator, and each token is its own.

## Consequences

- Without access to the log or the state folder, nobody can sign in. Whoever has the state folder has everything anyway: the key of the secrets is there.
- The first code is in the log. A log that is sent elsewhere has it for 15 minutes of use, once.
- Someone who can reach Runtime can stop others from signing in by sending wrong codes. Sessions and tokens keep working.
- Without HTTPS on a network, the cookie and tokens can be read on the way. Runtime does not do TLS; the documentation must say to put a proxy before it.
- A user with a host name such as `amaru.home.arpa` has to add it to `names`. The refusal says so.

## Migration impact

Light's token is not taken over. The user signs in once.

## Alternatives considered

- **The launch flow of ADR-0034.** Rejected: it needs a browser on the same machine.
- **A password.** Rejected: one more secret to choose, store slowly and reset, for one person who can already read the state folder.
- **A shared token in the settings file, like Light.** Rejected: it cannot be revoked for one script and ends up in browser storage.
- **A limit per address.** Rejected: behind a proxy all callers have one address, and a header that says otherwise can be forged.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.
