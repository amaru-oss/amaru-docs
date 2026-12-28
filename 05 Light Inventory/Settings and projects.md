---
title: Settings and projects
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Configuration
disposition: adapt
current_owner: Amaru Light, settings, configure and live modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env AMARU_CONFIG", "route DELETE /api/projects/{owner}/{name}", "route GET /api/settings/policy", "route POST /api/projects", "route PUT /api/projects/{owner}/{name}", "route PUT /api/settings/policy", "setting DaemonSettings.projects", "setting ProjectSettings.repo", "table projects", "table settings"]
issues: ["amaru-light#228", "amaru-light#269", "amaru-light#291"]
---

# Settings and projects

## What it does

Holds projects and policy, from a file or from the page, and applies changes without a restart.

## Evidence

- [`src/settings.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/settings.rs): `DaemonSettings`, `ProjectSettings`
- [`src/settings/stored.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/settings/stored.rs): `Stored`, `compose`, `Policy`
- [`src/live.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/live.rs): `reload`, `reload_file`
- [`src/configure.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/configure.rs): `save_project`, `save_policy`

## Current behavior

Every key has one owner: the file or the page. Unknown keys are errors. A running job keeps the settings it started with. SIGHUP reads the file again.

## Rationale

One owner per key and strict parsing avoid silent mistakes.

## Dependencies

Store.

## Migration impact

The file keeps what is needed to start. Everything else is a record with a revision. An Execution pins the digest of its settings. The importer reads both sources and reports each key it does not take.

## Regression plan

Load Light's `examples/` with the importer. Test two edits of the same revision.

## Acceptance gate

Every Light key is imported, renamed or reported by name. None is dropped in silence.

## Progress

- The settings file of Runtime is built: four keys, an unknown key is an error, and a relative state folder becomes absolute ([amaru-light#691](https://github.com/amaru-oss/amaru-light/pull/691), [CI run](https://github.com/amaru-oss/amaru-light/actions/runs/52151546508)). See [Architecture of amaru-runtime](../08%20Engineering/amaru-runtime/architecture.md).
- Projects and the policy are records with a revision, and each setting in Light's `examples/` has a row that says where it went ([light-keys.txt](https://github.com/amaru-oss/amaru-light/blob/main/runtime/src/api/tests/light-keys.txt), [amaru-light#525](https://github.com/amaru-oss/amaru-light/issues/525)). One is dropped: `web.enabled`, as Runtime always serves its API.
- The importer is not built, so the gate is not passed.
