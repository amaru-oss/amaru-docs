---
title: GitHub access
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Forge
disposition: preserve
current_owner: Amaru Light, amaru-forge crate
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env AMARU_GITHUB_HOST", "env GH_TOKEN", "env GITHUB_TOKEN", "route POST /api/projects/{owner}/{name}/access", "setting DaemonSettings.bot_login", "setting DaemonSettings.gh", "setting DaemonSettings.github_host"]
issues: ["amaru-light#100", "amaru-light#308", "amaru-light#453"]
---

# GitHub access

## What it does

Reads and writes GitHub as a bot account, at a low cost in rate limit.

## Evidence

- [`forge/src/github.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/github.rs): `GitHub`
- [`forge/src/github/api.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/github/api.rs): `GitHubApi`, `GhCli`, `Refused`
- [`src/access.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/access.rs): `check`, `AccessReport`

## Current behavior

Goes through the `gh` command behind an interface. Unchanged answers cost nothing because of ETags. Works with GitHub Enterprise. The page can test what a project's account may do. The rules for that are in `forge/src/access.rs`, and Runtime uses them too.

## Rationale

The interface, the cache and the permission checks are proven.

## Dependencies

HTTP client, secrets.

## Migration impact

The adapter stays behind the forge port. An implementation without `gh` can follow. The token stays in Runtime and is not given to workloads, which today receive `GH_TOKEN`.

## Regression plan

Port the scenarios with a warm cache, first `answers_a_comment_after_a_warm_cache`. Port `test_connection_signs_in_to_a_jira_that_takes_basic_auth` for the access report.

## Acceptance gate

An idle installation makes only conditional calls, and no workload holds the bot's token.
