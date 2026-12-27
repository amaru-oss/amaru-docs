---
title: Architecture of amaru-runtime
type: engineering
status: active
owner: Runtime
products: ["runtime"]
source: amaru-light@6aea70412c2f29d6ae7fd636d27500d40f7b885d:runtime
---

# Architecture of amaru-runtime

The program `amaru-runtime` is the crate `runtime/` of `amaru-light` ([0137](../../03%20Decisions/0137-runtime-and-host-are-built-in-the-amaru-light-repository.md)). What it will do is in [Runtime](../../01%20Products/Runtime.md). This note says what is built.

Today it starts, answers `GET /v1/health` and stops. It does no work and is not released.

## Modules

| Module | Job |
|---|---|
| `domain` | What Runtime is about. No I/O, no framework, no other module |
| `store` | What it keeps. For now the state folder and its lock |
| `api` | The HTTP API of `openapi/runtime.yaml` |
| `scheduler` | The tasks of the process, and how they end |
| `adapters` | The log and the system's signals. Forges, trackers and the container engine come here |
| `settings` | The settings file |
| `compose` | The only place that builds the others and connects them |

`runtime/tests/boundary.rs` checks two borders:

- It compiles `domain` without the rest of the crate, so an import of another module does not compile. It also looks for the names of I/O modules and of the crate's dependencies in it. `chrono` is the one dependency that `domain` may use.
- It follows `Cargo.lock` from `amaru-runtime` and fails when it reaches `amaru-light`.

That `store`, `api`, `scheduler` and `adapters` do not use each other is a rule for reviewers. No test checks it.

## Start and stop

1. Read the settings file. An unknown key is an error. A relative `state_dir` starts at the file's folder and becomes absolute.
2. Lock the state folder. A second process on it ends with an error. The system releases the lock when the process ends, also after a kill.
3. Listen, 127.0.0.1:8775 by default. Amaru Light and its Wanaku use 8765 and 8080.
4. On SIGTERM or Ctrl-C, take no new connections and finish the running requests, for at most 8 seconds. `podman stop` kills after 10.

## Settings

`examples/amaru-runtime.yaml` has every key with its default: `state_dir`, `listen`, `database` (only `sqlite`) and `engine` (`auto`, `podman` or `docker`, not used yet). Everything else will be a record in the store.

## Log

One JSON object per line on stderr, with `time`, `level` and `event`. A field never holds a secret or a whole value that may have one. The error about a wrong `database` does not repeat it, because the address of a database can hold a password.
